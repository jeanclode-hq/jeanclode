"""FastAPI dependencies for authentication and authorization."""

import logging
from dataclasses import dataclass
from uuid import UUID

from fastapi import Cookie, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from api.context import get_current_app
from api.database.organization import db_get_org_by_id
from api.database.workspace import db_is_workspace_member
from api.models import User
from api.plugins.web.session import SessionManager

from .enums import OAuthProvider

logger = logging.getLogger(__name__)


@dataclass(frozen=True, slots=True)
class CurrentUser:
    """The authenticated caller as carried by the session: a user id only.

    Identities and profile fields are authorization input and are never cached
    in the session. Handlers that read them load the full ``User`` fresh from
    the database in their own session (``db_get_user_with_identities``).
    """

    id: UUID


def _get_sessions() -> SessionManager:
    """Get the session manager from the web plugin."""
    app = get_current_app()
    if not app.web:
        raise HTTPException(status_code=503, detail="Web plugin not available")
    return app.web.sessions


# =============================================================================
# Authentication
# =============================================================================


async def get_current_user_id(
    jeanclode_session: str | None = Cookie(None),
) -> UUID:
    """Authenticated user id from the Redis session — no database round trip.

    Raises:
        HTTPException: If not authenticated or the session is invalid
    """
    if not jeanclode_session:
        raise HTTPException(
            status_code=401,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    sessions = _get_sessions()
    session_data = await sessions.get(jeanclode_session)
    if not session_data:
        raise HTTPException(status_code=401, detail="Session expired or invalid")

    await sessions.refresh(jeanclode_session, session_data)

    try:
        return UUID(session_data.user_id)
    except ValueError as e:
        raise HTTPException(status_code=401, detail="Session expired or invalid") from e


async def get_current_user(
    current_user_id: UUID = Depends(get_current_user_id),
) -> CurrentUser:
    """The authenticated caller for handlers that only need ``current_user.id``.

    No database work happens here: handlers that check workspace/org membership
    already query it per request, and handlers that read identities or profile
    fields load the user fresh in their own session.
    """
    return CurrentUser(id=current_user_id)


async def require_provider_enabled(provider: OAuthProvider) -> None:
    """Raises 503 if the given OAuth provider is not configured."""
    app = get_current_app()
    if not app.oauth or not app.oauth.is_provider_enabled(provider.value):
        raise HTTPException(
            status_code=503,
            detail=f"{provider.value.capitalize()} login is not available",
        )


# =============================================================================
# Authorization — workspace access
# =============================================================================


async def verify_workspace_access(
    workspace_id: str = Query(..., description="Workspace ID"),
    current_user: CurrentUser = Depends(get_current_user),
) -> CurrentUser:
    """Dependency that verifies the user is a member of the given workspace.

    Returns:
        The authenticated user

    Raises:
        HTTPException: 403 if user is not a workspace member
    """
    app = get_current_app()
    if not app.database:
        raise HTTPException(status_code=503, detail="Database not available")

    try:
        ws_id = UUID(workspace_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail="Invalid workspace ID") from e

    is_member = await app.database.run_in_session(
        lambda db: db_is_workspace_member(db, ws_id, current_user.id)
    )
    if not is_member:
        raise HTTPException(status_code=403, detail="You don't have access to this workspace")

    return current_user


# =============================================================================
# Authorization — organization access
# =============================================================================


# Access to an org is workspace-scoped on purpose: any member of the workspace
# an org belongs to can see and manage it, whether or not they hold a
# membership on the provider side. Mirroring provider memberships (Sentry's
# especially) left legitimate teammates locked out of connections their own
# workspace owns.


def _org_workspace_id(db: Session, org_id: UUID) -> UUID:
    """Workspace owning ``org_id``, or 403 if the org is unknown/unclaimed."""
    org = db_get_org_by_id(db, org_id)
    if not org or org.workspace_id is None:
        raise HTTPException(status_code=403, detail="You don't have access to this organization")
    return org.workspace_id


async def verify_org_access(
    org_id: UUID = Query(..., description="Organization ID"),
    current_user: CurrentUser = Depends(get_current_user),
) -> CurrentUser:
    """Dependency that verifies the user is a member of the org's workspace.

    Returns:
        The authenticated user

    Raises:
        HTTPException: 403 if the user is not a member of that workspace
    """
    app = get_current_app()
    if not app.database:
        raise HTTPException(status_code=503, detail="Database not available")

    def _check(db: Session) -> bool:
        return db_is_workspace_member(db, _org_workspace_id(db, org_id), current_user.id)

    if not await app.database.run_in_session(_check):
        raise HTTPException(status_code=403, detail="You don't have access to this organization")

    return current_user


# Both helpers below take the handler's own session rather than opening one.
# They run mid-handler, while that session is holding a pooled connection for
# an uncommitted transaction, so a session of their own would make every such
# request occupy two slots of the pool at once — halving how many dashboard
# users the pool can serve, and exhausting it under an ordinary burst.


def verify_org_access_from_body(db: Session, user: User | CurrentUser, org_id: UUID) -> None:
    """Check org access when org_id comes from a path param or request body.

    Call this inside the route handler after extracting the param, passing the
    handler's own session.

    Raises:
        HTTPException: 403 if the user is not a member of the org's workspace
    """
    if not db_is_workspace_member(db, _org_workspace_id(db, org_id), user.id):
        raise HTTPException(status_code=403, detail="You don't have access to this organization")


def verify_workspace_access_from_path(
    db: Session, user: User | CurrentUser, workspace_id: UUID
) -> None:
    """Check workspace access when workspace_id comes from a path param.

    Call this inside the route handler after extracting the path param,
    passing the handler's own session.

    Raises:
        HTTPException: 403 if user has no membership in the workspace
    """
    if not db_is_workspace_member(db, workspace_id, user.id):
        raise HTTPException(status_code=403, detail="You don't have access to this workspace")
