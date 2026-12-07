from __future__ import annotations

import logging

from coasti_planner.extension.sdk import Action, Extension, User
from pydantic import BaseModel

log = logging.getLogger(__name__)


class NotificationParams(BaseModel):
    message: str
    sender: str


def _notify_with_params(
    *, extension: Extension, user: User, params: NotificationParams
) -> None:
    log.info("Notification from %s: %s", params.sender, params.message)


dummy_notify_with_params = Action(
    id="dummy_notify_with_params",
    name="Notify with parameters",
    description="Notify the backend with a validated message and sender.",
    run=_notify_with_params,
)
