"""How many pooled connections one dashboard request is allowed to check out.

The number the pool can serve concurrently is (pool_size + max_overflow)
divided by whatever a single request holds at once, so a handler that quietly
takes an extra session — its own plus one opened by the auth dependency or by
an access check — halves how many people can use the dashboard before
``QueuePool limit ... reached``.

The auth dependency now reads only the user id from the Redis session and
opens no session of its own. Handlers that read identities or profile fields
load the full user in the session they already hold, so the only checkouts a
request makes are the handler's own transactions.
"""

from unittest.mock import AsyncMock, patch

from sqlalchemy import event

from api.database import db_create_org, db_create_repository, db_create_workspace
from tests.utils.access import grant_org_access


def _checkouts(app, fn):
    """Run ``fn`` and report ``(peak, total)`` pooled connection checkouts."""
    engine = app.database.engine
    live = 0
    peak = 0
    total = 0

    def on_checkout(*_args):
        nonlocal live, peak, total
        live += 1
        total += 1
        peak = max(peak, live)

    def on_checkin(*_args):
        nonlocal live
        live -= 1

    event.listen(engine, "checkout", on_checkout)
    event.listen(engine, "checkin", on_checkin)
    try:
        fn()
    finally:
        event.remove(engine, "checkout", on_checkout)
        event.remove(engine, "checkin", on_checkin)
    return peak, total


def _org_with_repo(app, user_id):
    with app.database.session() as db:
        ws = db_create_workspace(db=db, name="pool-ws", slug="pool-ws")
        org = db_create_org(
            db=db,
            workspace_id=ws.id,
            name="pool-org",
            external_org_id="pool-1",
            installation_id="inst-pool",
            provider="github",
            base_url="https://github.com",
        )
        grant_org_access(db, org, user_id)
        db.commit()
        repo = db_create_repository(
            db=db,
            org_id=org.id,
            external_id="pool-ext-1",
            name="pool-org/api",
            web_url="https://github.com/pool-org/api",
            provider="github",
            provider_url="https://github.com",
        )
        return str(org.id), str(repo.id)


def test_repo_list_holds_one_connection(auth_client, app, mock_auth):
    """Id-only read: auth takes no connection and the access check shares the handler's."""
    org_id, _ = _org_with_repo(app, mock_auth.id)

    peak, total = _checkouts(
        app, lambda: auth_client.get(f"/repos?org_id={org_id}").raise_for_status()
    )
    assert (peak, total) == (1, 1)


def test_repo_settings_write_holds_one_connection(auth_client, app, mock_auth):
    """The path that fell over in production: an org access check mid-handler."""
    _, repo_id = _org_with_repo(app, mock_auth.id)

    peak, total = _checkouts(
        app,
        lambda: auth_client.patch(
            f"/repos/{repo_id}/settings", json={"enabled": False}
        ).raise_for_status(),
    )
    # Two transactions: the handler's read, then commit + refresh. Auth adds none.
    assert (peak, total) == (1, 2)


def test_network_hosts_holds_one_connection(auth_client, app, mock_auth):
    org_id, _ = _org_with_repo(app, mock_auth.id)

    peak, total = _checkouts(
        app, lambda: auth_client.get(f"/organizations/{org_id}/network/hosts").raise_for_status()
    )
    assert (peak, total) == (1, 1)


@patch("api.routers.organizations.route.get_faststream_broker")
def test_org_settings_write_loads_user_in_the_handlers_session(
    mock_broker, auth_client, app, mock_auth
):
    """Full-user async handler: access check, user load and write share one session."""
    mock_broker.return_value = AsyncMock()
    org_id, _ = _org_with_repo(app, mock_auth.id)

    peak, total = _checkouts(
        app,
        lambda: auth_client.patch(
            f"/organizations/{org_id}/settings",
            json={"triggers": {"review": "manual"}},
        ).raise_for_status(),
    )
    # The write and its read-back are the handler's own two transactions.
    assert (peak, total) == (1, 2)


def test_auth_me_holds_one_connection(auth_client, app, mock_auth):
    """Full-user async handler: loads the user in a single run_in_session."""
    peak, total = _checkouts(app, lambda: auth_client.get("/auth/me").raise_for_status())
    assert (peak, total) == (1, 1)
