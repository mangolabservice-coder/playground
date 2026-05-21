from typing import Literal, cast

GetAllDonationsFilterinstrumentTypeType0 = Literal[
    "ACH",
    "American Express",
    "Card",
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

GET_ALL_DONATIONS_FILTERINSTRUMENT_TYPE_TYPE_0_VALUES: set[GetAllDonationsFilterinstrumentTypeType0] = {
    "ACH",
    "American Express",
    "Card",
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


def check_get_all_donations_filterinstrument_type_type_0(value: str) -> GetAllDonationsFilterinstrumentTypeType0:
    if value in GET_ALL_DONATIONS_FILTERINSTRUMENT_TYPE_TYPE_0_VALUES:
        return cast(GetAllDonationsFilterinstrumentTypeType0, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_ALL_DONATIONS_FILTERINSTRUMENT_TYPE_TYPE_0_VALUES!r}"
    )
