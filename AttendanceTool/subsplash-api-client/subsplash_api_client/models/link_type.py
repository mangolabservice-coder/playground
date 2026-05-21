from typing import Literal, cast

LinkType = Literal[
    "contact", "donation", "external_browser", "internal_browser", "snappages_page", "subsplash_giving", "video"
]

LINK_TYPE_VALUES: set[LinkType] = {
    "contact",
    "donation",
    "external_browser",
    "internal_browser",
    "snappages_page",
    "subsplash_giving",
    "video",
}


def check_link_type(value: str) -> LinkType:
    if value in LINK_TYPE_VALUES:
        return cast(LinkType, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LINK_TYPE_VALUES!r}")
