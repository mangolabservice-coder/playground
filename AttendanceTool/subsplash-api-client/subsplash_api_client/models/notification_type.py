from typing import Literal, cast

NotificationType = Literal["check_in_label", "group_attendance", "volunteer_request"]

NOTIFICATION_TYPE_VALUES: set[NotificationType] = {
    "check_in_label",
    "group_attendance",
    "volunteer_request",
}


def check_notification_type(value: str) -> NotificationType:
    if value in NOTIFICATION_TYPE_VALUES:
        return cast(NotificationType, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NOTIFICATION_TYPE_VALUES!r}")
