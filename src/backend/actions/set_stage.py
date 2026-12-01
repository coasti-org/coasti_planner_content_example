from __future__ import annotations

from typing import TYPE_CHECKING

from coasti_planner.extension.sdk import Action

if TYPE_CHECKING:
    from coasti_planner.extension.sdk import Extension, User

# Each action writes one stage into the single process_state row, which the
# current_stage outlet reads back. The SQL is inline because the statements are
# small; larger queries can live in a neighbouring .sql file instead.


def _stage_action(
    action_id: str,
    name: str,
    description: str,
    stage: str,
) -> Action:
    """Build an action that writes ``stage`` into the process state."""

    def run(*, extension: Extension, user: User) -> None:
        extension.database.execute_query(
            "UPDATE process_state SET current_stage = :stage;",
            {"stage": stage},
            user=user,
        )

    return Action(id=action_id, name=name, description=description, run=run)


set_stage_draft = _stage_action(
    "set_stage_draft",
    "Set stage to draft",
    "Write 'draft' into process_state.current_stage.",
    "draft",
)

set_stage_locked = _stage_action(
    "set_stage_locked",
    "Set stage to locked",
    "Write 'locked' into process_state.current_stage.",
    "locked",
)

set_stage_done = _stage_action(
    "set_stage_done",
    "Set stage to done",
    "Write 'done' into process_state.current_stage.",
    "done",
)
