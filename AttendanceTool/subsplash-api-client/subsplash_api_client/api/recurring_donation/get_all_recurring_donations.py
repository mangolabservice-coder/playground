import datetime
from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_all_recurring_donations_accept import (
    GetAllRecurringDonationsAccept,
)
from ...models.get_all_recurring_donations_filterstatus import (
    GetAllRecurringDonationsFilterstatus,
)
from ...models.get_all_recurring_donations_include_item import (
    GetAllRecurringDonationsIncludeItem,
)
from ...models.get_all_recurring_donations_response_200 import GetAllRecurringDonationsResponse200
from ...models.get_all_recurring_donations_sort_type_0 import (
    GetAllRecurringDonationsSortType0,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    filtersearch: str | Unset = UNSET,
    filterid: UUID | Unset = UNSET,
    filterapp_key: str | Unset = UNSET,
    filterorg_key: str | Unset = UNSET,
    filterdonor_id: UUID | Unset = UNSET,
    filterend_user_id: UUID | Unset = UNSET,
    filtercampus_id: UUID | Unset = UNSET,
    filterfund_id: UUID | Unset = UNSET,
    filterpaysource_id: UUID | Unset = UNSET,
    filterparent_id: UUID | Unset = UNSET,
    filtercurrency: str | Unset = UNSET,
    filternext_process_at: datetime.datetime | Unset = UNSET,
    filteramount: float | Unset = UNSET,
    filterdonor_covered_fee: bool | Unset = UNSET,
    filterstatus: GetAllRecurringDonationsFilterstatus | Unset = UNSET,
    sort: GetAllRecurringDonationsSortType0 | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
    include: list[GetAllRecurringDonationsIncludeItem] | Unset = UNSET,
    accept: GetAllRecurringDonationsAccept | Unset = "application/hal+json",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(accept, Unset):
        headers["Accept"] = str(accept)

    params: dict[str, Any] = {}

    params["filter[search]"] = filtersearch

    json_filterid: str | Unset = UNSET
    if not isinstance(filterid, Unset):
        json_filterid = str(filterid)
    params["filter[id]"] = json_filterid

    params["filter[app_key]"] = filterapp_key

    params["filter[org_key]"] = filterorg_key

    json_filterdonor_id: str | Unset = UNSET
    if not isinstance(filterdonor_id, Unset):
        json_filterdonor_id = str(filterdonor_id)
    params["filter[donor.id]"] = json_filterdonor_id

    json_filterend_user_id: str | Unset = UNSET
    if not isinstance(filterend_user_id, Unset):
        json_filterend_user_id = str(filterend_user_id)
    params["filter[end-user.id]"] = json_filterend_user_id

    json_filtercampus_id: str | Unset = UNSET
    if not isinstance(filtercampus_id, Unset):
        json_filtercampus_id = str(filtercampus_id)
    params["filter[campus.id]"] = json_filtercampus_id

    json_filterfund_id: str | Unset = UNSET
    if not isinstance(filterfund_id, Unset):
        json_filterfund_id = str(filterfund_id)
    params["filter[fund.id]"] = json_filterfund_id

    json_filterpaysource_id: str | Unset = UNSET
    if not isinstance(filterpaysource_id, Unset):
        json_filterpaysource_id = str(filterpaysource_id)
    params["filter[paysource.id]"] = json_filterpaysource_id

    json_filterparent_id: str | Unset = UNSET
    if not isinstance(filterparent_id, Unset):
        json_filterparent_id = str(filterparent_id)
    params["filter[parent.id]"] = json_filterparent_id

    params["filter[currency]"] = filtercurrency

    json_filternext_process_at: str | Unset = UNSET
    if not isinstance(filternext_process_at, Unset):
        json_filternext_process_at = filternext_process_at.isoformat()
    params["filter[next_process_at]"] = json_filternext_process_at

    params["filter[amount]"] = filteramount

    params["filter[donor_covered_fee]"] = filterdonor_covered_fee

    json_filterstatus: str | Unset = UNSET
    if not isinstance(filterstatus, Unset):
        json_filterstatus = filterstatus

    params["filter[status]"] = json_filterstatus

    json_sort: str | Unset
    if isinstance(sort, Unset):
        json_sort = UNSET
    else:
        json_sort = sort

    params["sort"] = json_sort

    params["page[number]"] = pagenumber

    params["page[size]"] = pagesize

    json_include: list[str] | Unset = UNSET
    if not isinstance(include, Unset):
        json_include = []
        for include_item_data in include:
            include_item: str = include_item_data
            json_include.append(include_item)

    params["include"] = json_include

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/recurring-donations",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | GetAllRecurringDonationsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAllRecurringDonationsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | GetAllRecurringDonationsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    filtersearch: str | Unset = UNSET,
    filterid: UUID | Unset = UNSET,
    filterapp_key: str | Unset = UNSET,
    filterorg_key: str | Unset = UNSET,
    filterdonor_id: UUID | Unset = UNSET,
    filterend_user_id: UUID | Unset = UNSET,
    filtercampus_id: UUID | Unset = UNSET,
    filterfund_id: UUID | Unset = UNSET,
    filterpaysource_id: UUID | Unset = UNSET,
    filterparent_id: UUID | Unset = UNSET,
    filtercurrency: str | Unset = UNSET,
    filternext_process_at: datetime.datetime | Unset = UNSET,
    filteramount: float | Unset = UNSET,
    filterdonor_covered_fee: bool | Unset = UNSET,
    filterstatus: GetAllRecurringDonationsFilterstatus | Unset = UNSET,
    sort: GetAllRecurringDonationsSortType0 | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
    include: list[GetAllRecurringDonationsIncludeItem] | Unset = UNSET,
    accept: GetAllRecurringDonationsAccept | Unset = "application/hal+json",
) -> Response[ErrorResponse | GetAllRecurringDonationsResponse200]:
    """List RecurringDonations

     By default, this endpoint does not return `RecurringDonations` with the `canceled` status.

    Args:
        filtersearch (str | Unset):
        filterid (UUID | Unset):
        filterapp_key (str | Unset):
        filterorg_key (str | Unset):
        filterdonor_id (UUID | Unset):
        filterend_user_id (UUID | Unset):
        filtercampus_id (UUID | Unset):
        filterfund_id (UUID | Unset):
        filterpaysource_id (UUID | Unset):
        filterparent_id (UUID | Unset):
        filtercurrency (str | Unset):
        filternext_process_at (datetime.datetime | Unset):
        filteramount (float | Unset):
        filterdonor_covered_fee (bool | Unset):
        filterstatus (GetAllRecurringDonationsFilterstatus | Unset):
        sort (GetAllRecurringDonationsSortType0 | Unset):
        pagenumber (int | Unset):
        pagesize (int | Unset):
        include (list[GetAllRecurringDonationsIncludeItem] | Unset):
        accept (GetAllRecurringDonationsAccept | Unset):  Default: 'application/hal+json'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetAllRecurringDonationsResponse200]
    """

    kwargs = _get_kwargs(
        filtersearch=filtersearch,
        filterid=filterid,
        filterapp_key=filterapp_key,
        filterorg_key=filterorg_key,
        filterdonor_id=filterdonor_id,
        filterend_user_id=filterend_user_id,
        filtercampus_id=filtercampus_id,
        filterfund_id=filterfund_id,
        filterpaysource_id=filterpaysource_id,
        filterparent_id=filterparent_id,
        filtercurrency=filtercurrency,
        filternext_process_at=filternext_process_at,
        filteramount=filteramount,
        filterdonor_covered_fee=filterdonor_covered_fee,
        filterstatus=filterstatus,
        sort=sort,
        pagenumber=pagenumber,
        pagesize=pagesize,
        include=include,
        accept=accept,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    filtersearch: str | Unset = UNSET,
    filterid: UUID | Unset = UNSET,
    filterapp_key: str | Unset = UNSET,
    filterorg_key: str | Unset = UNSET,
    filterdonor_id: UUID | Unset = UNSET,
    filterend_user_id: UUID | Unset = UNSET,
    filtercampus_id: UUID | Unset = UNSET,
    filterfund_id: UUID | Unset = UNSET,
    filterpaysource_id: UUID | Unset = UNSET,
    filterparent_id: UUID | Unset = UNSET,
    filtercurrency: str | Unset = UNSET,
    filternext_process_at: datetime.datetime | Unset = UNSET,
    filteramount: float | Unset = UNSET,
    filterdonor_covered_fee: bool | Unset = UNSET,
    filterstatus: GetAllRecurringDonationsFilterstatus | Unset = UNSET,
    sort: GetAllRecurringDonationsSortType0 | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
    include: list[GetAllRecurringDonationsIncludeItem] | Unset = UNSET,
    accept: GetAllRecurringDonationsAccept | Unset = "application/hal+json",
) -> ErrorResponse | GetAllRecurringDonationsResponse200 | None:
    """List RecurringDonations

     By default, this endpoint does not return `RecurringDonations` with the `canceled` status.

    Args:
        filtersearch (str | Unset):
        filterid (UUID | Unset):
        filterapp_key (str | Unset):
        filterorg_key (str | Unset):
        filterdonor_id (UUID | Unset):
        filterend_user_id (UUID | Unset):
        filtercampus_id (UUID | Unset):
        filterfund_id (UUID | Unset):
        filterpaysource_id (UUID | Unset):
        filterparent_id (UUID | Unset):
        filtercurrency (str | Unset):
        filternext_process_at (datetime.datetime | Unset):
        filteramount (float | Unset):
        filterdonor_covered_fee (bool | Unset):
        filterstatus (GetAllRecurringDonationsFilterstatus | Unset):
        sort (GetAllRecurringDonationsSortType0 | Unset):
        pagenumber (int | Unset):
        pagesize (int | Unset):
        include (list[GetAllRecurringDonationsIncludeItem] | Unset):
        accept (GetAllRecurringDonationsAccept | Unset):  Default: 'application/hal+json'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetAllRecurringDonationsResponse200
    """

    return sync_detailed(
        client=client,
        filtersearch=filtersearch,
        filterid=filterid,
        filterapp_key=filterapp_key,
        filterorg_key=filterorg_key,
        filterdonor_id=filterdonor_id,
        filterend_user_id=filterend_user_id,
        filtercampus_id=filtercampus_id,
        filterfund_id=filterfund_id,
        filterpaysource_id=filterpaysource_id,
        filterparent_id=filterparent_id,
        filtercurrency=filtercurrency,
        filternext_process_at=filternext_process_at,
        filteramount=filteramount,
        filterdonor_covered_fee=filterdonor_covered_fee,
        filterstatus=filterstatus,
        sort=sort,
        pagenumber=pagenumber,
        pagesize=pagesize,
        include=include,
        accept=accept,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    filtersearch: str | Unset = UNSET,
    filterid: UUID | Unset = UNSET,
    filterapp_key: str | Unset = UNSET,
    filterorg_key: str | Unset = UNSET,
    filterdonor_id: UUID | Unset = UNSET,
    filterend_user_id: UUID | Unset = UNSET,
    filtercampus_id: UUID | Unset = UNSET,
    filterfund_id: UUID | Unset = UNSET,
    filterpaysource_id: UUID | Unset = UNSET,
    filterparent_id: UUID | Unset = UNSET,
    filtercurrency: str | Unset = UNSET,
    filternext_process_at: datetime.datetime | Unset = UNSET,
    filteramount: float | Unset = UNSET,
    filterdonor_covered_fee: bool | Unset = UNSET,
    filterstatus: GetAllRecurringDonationsFilterstatus | Unset = UNSET,
    sort: GetAllRecurringDonationsSortType0 | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
    include: list[GetAllRecurringDonationsIncludeItem] | Unset = UNSET,
    accept: GetAllRecurringDonationsAccept | Unset = "application/hal+json",
) -> Response[ErrorResponse | GetAllRecurringDonationsResponse200]:
    """List RecurringDonations

     By default, this endpoint does not return `RecurringDonations` with the `canceled` status.

    Args:
        filtersearch (str | Unset):
        filterid (UUID | Unset):
        filterapp_key (str | Unset):
        filterorg_key (str | Unset):
        filterdonor_id (UUID | Unset):
        filterend_user_id (UUID | Unset):
        filtercampus_id (UUID | Unset):
        filterfund_id (UUID | Unset):
        filterpaysource_id (UUID | Unset):
        filterparent_id (UUID | Unset):
        filtercurrency (str | Unset):
        filternext_process_at (datetime.datetime | Unset):
        filteramount (float | Unset):
        filterdonor_covered_fee (bool | Unset):
        filterstatus (GetAllRecurringDonationsFilterstatus | Unset):
        sort (GetAllRecurringDonationsSortType0 | Unset):
        pagenumber (int | Unset):
        pagesize (int | Unset):
        include (list[GetAllRecurringDonationsIncludeItem] | Unset):
        accept (GetAllRecurringDonationsAccept | Unset):  Default: 'application/hal+json'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetAllRecurringDonationsResponse200]
    """

    kwargs = _get_kwargs(
        filtersearch=filtersearch,
        filterid=filterid,
        filterapp_key=filterapp_key,
        filterorg_key=filterorg_key,
        filterdonor_id=filterdonor_id,
        filterend_user_id=filterend_user_id,
        filtercampus_id=filtercampus_id,
        filterfund_id=filterfund_id,
        filterpaysource_id=filterpaysource_id,
        filterparent_id=filterparent_id,
        filtercurrency=filtercurrency,
        filternext_process_at=filternext_process_at,
        filteramount=filteramount,
        filterdonor_covered_fee=filterdonor_covered_fee,
        filterstatus=filterstatus,
        sort=sort,
        pagenumber=pagenumber,
        pagesize=pagesize,
        include=include,
        accept=accept,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    filtersearch: str | Unset = UNSET,
    filterid: UUID | Unset = UNSET,
    filterapp_key: str | Unset = UNSET,
    filterorg_key: str | Unset = UNSET,
    filterdonor_id: UUID | Unset = UNSET,
    filterend_user_id: UUID | Unset = UNSET,
    filtercampus_id: UUID | Unset = UNSET,
    filterfund_id: UUID | Unset = UNSET,
    filterpaysource_id: UUID | Unset = UNSET,
    filterparent_id: UUID | Unset = UNSET,
    filtercurrency: str | Unset = UNSET,
    filternext_process_at: datetime.datetime | Unset = UNSET,
    filteramount: float | Unset = UNSET,
    filterdonor_covered_fee: bool | Unset = UNSET,
    filterstatus: GetAllRecurringDonationsFilterstatus | Unset = UNSET,
    sort: GetAllRecurringDonationsSortType0 | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
    include: list[GetAllRecurringDonationsIncludeItem] | Unset = UNSET,
    accept: GetAllRecurringDonationsAccept | Unset = "application/hal+json",
) -> ErrorResponse | GetAllRecurringDonationsResponse200 | None:
    """List RecurringDonations

     By default, this endpoint does not return `RecurringDonations` with the `canceled` status.

    Args:
        filtersearch (str | Unset):
        filterid (UUID | Unset):
        filterapp_key (str | Unset):
        filterorg_key (str | Unset):
        filterdonor_id (UUID | Unset):
        filterend_user_id (UUID | Unset):
        filtercampus_id (UUID | Unset):
        filterfund_id (UUID | Unset):
        filterpaysource_id (UUID | Unset):
        filterparent_id (UUID | Unset):
        filtercurrency (str | Unset):
        filternext_process_at (datetime.datetime | Unset):
        filteramount (float | Unset):
        filterdonor_covered_fee (bool | Unset):
        filterstatus (GetAllRecurringDonationsFilterstatus | Unset):
        sort (GetAllRecurringDonationsSortType0 | Unset):
        pagenumber (int | Unset):
        pagesize (int | Unset):
        include (list[GetAllRecurringDonationsIncludeItem] | Unset):
        accept (GetAllRecurringDonationsAccept | Unset):  Default: 'application/hal+json'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetAllRecurringDonationsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            filtersearch=filtersearch,
            filterid=filterid,
            filterapp_key=filterapp_key,
            filterorg_key=filterorg_key,
            filterdonor_id=filterdonor_id,
            filterend_user_id=filterend_user_id,
            filtercampus_id=filtercampus_id,
            filterfund_id=filterfund_id,
            filterpaysource_id=filterpaysource_id,
            filterparent_id=filterparent_id,
            filtercurrency=filtercurrency,
            filternext_process_at=filternext_process_at,
            filteramount=filteramount,
            filterdonor_covered_fee=filterdonor_covered_fee,
            filterstatus=filterstatus,
            sort=sort,
            pagenumber=pagenumber,
            pagesize=pagesize,
            include=include,
            accept=accept,
        )
    ).parsed
