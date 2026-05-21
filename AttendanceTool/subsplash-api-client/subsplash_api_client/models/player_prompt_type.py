from typing import Literal, cast

PlayerPromptType = Literal["give"]

PLAYER_PROMPT_TYPE_VALUES: set[PlayerPromptType] = {
    "give",
}


def check_player_prompt_type(value: str) -> PlayerPromptType:
    if value in PLAYER_PROMPT_TYPE_VALUES:
        return cast(PlayerPromptType, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PLAYER_PROMPT_TYPE_VALUES!r}")
