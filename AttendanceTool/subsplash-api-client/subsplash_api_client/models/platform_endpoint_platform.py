from typing import Literal, cast

PlatformEndpointPlatform = Literal["google_play", "itunes", "itunes_sandbox"]

PLATFORM_ENDPOINT_PLATFORM_VALUES: set[PlatformEndpointPlatform] = {
    "google_play",
    "itunes",
    "itunes_sandbox",
}


def check_platform_endpoint_platform(value: str) -> PlatformEndpointPlatform:
    if value in PLATFORM_ENDPOINT_PLATFORM_VALUES:
        return cast(PlatformEndpointPlatform, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PLATFORM_ENDPOINT_PLATFORM_VALUES!r}")
