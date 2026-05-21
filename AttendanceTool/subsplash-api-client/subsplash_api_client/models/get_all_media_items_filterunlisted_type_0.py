from typing import Literal, cast

GetAllMediaItemsFilterunlistedType0 = Literal["exclude", "include"]

GET_ALL_MEDIA_ITEMS_FILTERUNLISTED_TYPE_0_VALUES: set[GetAllMediaItemsFilterunlistedType0] = {
    "exclude",
    "include",
}


def check_get_all_media_items_filterunlisted_type_0(value: str) -> GetAllMediaItemsFilterunlistedType0:
    if value in GET_ALL_MEDIA_ITEMS_FILTERUNLISTED_TYPE_0_VALUES:
        return cast(GetAllMediaItemsFilterunlistedType0, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_MEDIA_ITEMS_FILTERUNLISTED_TYPE_0_VALUES!r}")
