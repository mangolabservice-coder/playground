from typing import Literal, cast

InstrumentType = Literal[
    "ACH",
    "American Express",
    "Cash",
    "Cash equivalent",
    "Check",
    "DAF",
    "Diners Club",
    "Discover",
    "In kind",
    "JCB",
    "MasterCard",
    "Other",
    "Other Non-Trad",
    "QCD",
    "Visa",
]

INSTRUMENT_TYPE_VALUES: set[InstrumentType] = {
    "ACH",
    "American Express",
    "Cash",
    "Cash equivalent",
    "Check",
    "DAF",
    "Diners Club",
    "Discover",
    "In kind",
    "JCB",
    "MasterCard",
    "Other",
    "Other Non-Trad",
    "QCD",
    "Visa",
}


def check_instrument_type(value: str) -> InstrumentType:
    if value in INSTRUMENT_TYPE_VALUES:
        return cast(InstrumentType, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {INSTRUMENT_TYPE_VALUES!r}")
