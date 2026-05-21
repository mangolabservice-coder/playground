from typing import Literal, cast

RotateWebhookSecretBodyWhen = Literal["delayed", "now"]

ROTATE_WEBHOOK_SECRET_BODY_WHEN_VALUES: set[RotateWebhookSecretBodyWhen] = {
    "delayed",
    "now",
}


def check_rotate_webhook_secret_body_when(value: str) -> RotateWebhookSecretBodyWhen:
    if value in ROTATE_WEBHOOK_SECRET_BODY_WHEN_VALUES:
        return cast(RotateWebhookSecretBodyWhen, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ROTATE_WEBHOOK_SECRET_BODY_WHEN_VALUES!r}")
