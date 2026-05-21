from typing import Literal, cast

ListPaymentsFilterinstrumentType = Literal[
    "ACH", "Card", "Cash", "Cash equivalent", "Check", "DAF", "In kind", "Other", "Other Non-Trad", "QCD"
]

LIST_PAYMENTS_FILTERINSTRUMENT_TYPE_VALUES: set[ListPaymentsFilterinstrumentType] = {
    "ACH",
    "Card",
    "Cash",
    "Cash equivalent",
    "Check",
    "DAF",
    "In kind",
    "Other",
    "Other Non-Trad",
    "QCD",
}


def check_list_payments_filterinstrument_type(value: str) -> ListPaymentsFilterinstrumentType:
    if value in LIST_PAYMENTS_FILTERINSTRUMENT_TYPE_VALUES:
        return cast(ListPaymentsFilterinstrumentType, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_PAYMENTS_FILTERINSTRUMENT_TYPE_VALUES!r}")
