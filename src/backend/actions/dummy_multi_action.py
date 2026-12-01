from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

from coasti_planner.extension.sdk import (
    Action,
    ActionSequence,
    NotificationAction,
    Sql,
)

# imports from neighbouring modules should work:
from .dummy_notify_action import dummy_notify_action

if TYPE_CHECKING:
    from coasti_planner.extension.sdk import Extension, User

_DUMMY_SQL = Sql(_file=Path(__file__).parent / "dummy_sql_action.sql")


def update_dummy_table(*, extension: Extension, user: User) -> None:
    """Randomize the status of the first dummy-table row."""
    extension.database.execute_query(_DUMMY_SQL.query, user=user)


dummy_sql_action = Action(
    id="dummy_sql_action",
    name="Update the dummy table",
    description="Randomize the status of the first dummy-table row.",
    run=update_dummy_table,
)
another_notification = NotificationAction(
    id="another_notification",
    name="Show another notification",
    message="Another notification.",
)

dummy_multi_action = ActionSequence(
    id="dummy_multi_action",
    name="Update and notify",
    description="Update the dummy table and then show two notifications.",
    actions=[
        dummy_sql_action,
        dummy_notify_action,
        another_notification,
    ],
)
