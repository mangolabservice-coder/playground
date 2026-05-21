from typing import Literal, cast

InstrumentVerificationType = Literal["amounts", "descriptor_code"]

INSTRUMENT_VERIFICATION_TYPE_VALUES: set[InstrumentVerificationType] = {
    "amounts",
    "descriptor_code",
}


def check_instrument_verification_type(value: str) -> InstrumentVerificationType:
    if value in INSTRUMENT_VERIFICATION_TYPE_VALUES:
        return cast(InstrumentVerificationType, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {INSTRUMENT_VERIFICATION_TYPE_VALUES!r}")
