from typing import Literal, cast

UpdatedByUserInputType = Literal["user.accounts", "user.end-user-auth"]

UPDATED_BY_USER_INPUT_TYPE_VALUES: set[UpdatedByUserInputType] = {
    "user.accounts",
    "user.end-user-auth",
}


def check_updated_by_user_input_type(value: str) -> UpdatedByUserInputType:
    if value in UPDATED_BY_USER_INPUT_TYPE_VALUES:
        return cast(UpdatedByUserInputType, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATED_BY_USER_INPUT_TYPE_VALUES!r}")
