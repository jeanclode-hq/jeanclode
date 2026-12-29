"""User account lifecycle helpers."""

from uuid import UUID

from api.context import get_current_app
from api.database.user import db_delete_user


async def delete_user_account(user_id: UUID) -> bool:
    """Delete a user row and revoke every session the user still holds.

    Authentication reads only the user id from the session (the DB user load
    is gone from ``get_current_user``), so deleting the row is no longer caught
    by the next request. The sessions must be removed explicitly: call this
    whenever a user is deleted.
    """
    app = get_current_app()
    if not app.database:
        raise RuntimeError("Database plugin not enabled")

    with app.database.session() as db:
        deleted = db_delete_user(db, user_id)

    if deleted and app.web:
        await app.web.sessions.delete_all_for_user(user_id)

    return deleted
