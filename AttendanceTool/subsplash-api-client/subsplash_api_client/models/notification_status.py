from typing import Literal, cast

NotificationStatus = Literal["cancelled", "deleted", "draft", "pending", "scheduled", "sent", "to_send"]

NOTIFICATION_STATUS_VALUES: set[NotificationStatus] = {
    "cancelled",
    "deleted",
    "draft",
    "pending",
    "scheduled",
    "sent",
    "to_send",
}


def check_notification_status(value: str) -> NotificationStatus:
    if value in NOTIFICATION_STATUS_VALUES:
        return cast(NotificationStatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NOTIFICATION_STATUS_VALUES!r}")
