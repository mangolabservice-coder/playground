from typing import Literal, cast

BatchState = Literal["committed", "in_progress"]

BATCH_STATE_VALUES: set[BatchState] = {
    "committed",
    "in_progress",
}


def check_batch_state(value: str) -> BatchState:
    if value in BATCH_STATE_VALUES:
        return cast(BatchState, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BATCH_STATE_VALUES!r}")
