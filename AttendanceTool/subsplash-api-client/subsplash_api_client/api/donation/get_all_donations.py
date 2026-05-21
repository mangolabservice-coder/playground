import datetime
from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_all_donations_accept import GetAllDonationsAccept
from ...models.get_all_donations_collection_stats import (
    GetAllDonationsCollectionStats,
)
from ...models.get_all_donations_collection_total import (
    GetAllDonationsCollectionTotal,
)
from ...models.get_all_donations_filterfrequency_type_0 import (
    GetAllDonationsFilterfrequencyType0,
)
from ...models.get_all_donations_filterinstrument_type_type_0 import (
    GetAllDonationsFilterinstrumentTypeType0,
)
from ...models.get_all_donations_filterstatus import GetAllDonationsFilterstatus
from ...models.get_all_donations_include_item import GetAllDonationsIncludeItem
from ...models.get_all_donations_response_200 import GetAllDonationsResponse200
from ...models.get_all_donations_sort_type_0 import GetAllDonationsSortType0
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    filterid: UUID | Unset = UNSET,
    filterorg_key: str | Unset = UNSET,
    filterbatch_id: UUID | Unset = UNSET,
    filterend_user_id: UUID | Unset = UNSET,
    filterfund_id: UUID | Unset = UNSET,
    filterhidden: bool | Unset = UNSET,
    filterstatus: GetAllDonationsFilterstatus | Unset = UNSET,
    filterrefunded: bool | Unset = UNSET,
    filterauth_date: datetime.datetime | Unset = UNSET,
    filterauth_date_min: datetime.datetime | Unset = UNSET,
    filterauth_date_max: datetime.datetime | Unset = UNSET,
    filterupdated_at: datetime.datetime | Unset = UNSET,
    filterupdated_at_min: datetime.datetime | Unset = UNSET,
    filterupdated_at_max: datetime.datetime | Unset = UNSET,
    filtercampus_id: UUID | Unset = UNSET,
    filteramount: int | Unset = UNSET,
    filteramount_min: int | Unset = UNSET,
    filteramount_max: int | Unset = UNSET,
    filterrecurring_id: UUID | Unset = UNSET,
    filtertransfer_id: UUID | Unset = UNSET,
    filterinstrument_type: GetAllDonationsFilterinstrumentTypeType0 | Unset = UNSET,
    filterfrequency: GetAllDonationsFilterfrequencyType0 | Unset = UNSET,
    filtersearch: str | Unset = UNSET,
    sort: GetAllDonationsSortType0 | Unset = UNSET,
    include: list[GetAllDonationsIncludeItem] | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
    collection_total: GetAllDonationsCollectionTotal | Unset = "include",
    collection_stats: GetAllDonationsCollectionStats | Unset = "include",
    accept: GetAllDonationsAccept | Unset = "application/hal+json",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(collection_total, Unset):
        headers["Collection-Total"] = str(collection_total)

    if not isinstance(collection_stats, Unset):
        headers["Collection-Stats"] = str(collection_stats)

    if not isinstance(accept, Unset):
        headers["Accept"] = str(accept)

    params: dict[str, Any] = {}

    json_filterid: str | Unset = UNSET
    if not isinstance(filterid, Unset):
        json_filterid = str(filterid)
    params["filter[id]"] = json_filterid

    params["filter[org_key]"] = filterorg_key

    json_filterbatch_id: str | Unset = UNSET
    if not isinstance(filterbatch_id, Unset):
        json_filterbatch_id = str(filterbatch_id)
    params["filter[batch.id]"] = json_filterbatch_id

    json_filterend_user_id: str | Unset = UNSET
    if not isinstance(filterend_user_id, Unset):
        json_filterend_user_id = str(filterend_user_id)
    params["filter[end-user.id]"] = json_filterend_user_id

    json_filterfund_id: str | Unset = UNSET
    if not isinstance(filterfund_id, Unset):
        json_filterfund_id = str(filterfund_id)
    params["filter[fund.id]"] = json_filterfund_id

    params["filter[hidden]"] = filterhidden

    json_filterstatus: str | Unset = UNSET
    if not isinstance(filterstatus, Unset):
        json_filterstatus = filterstatus

    params["filter[status]"] = json_filterstatus

    params["filter[refunded]"] = filterrefunded

    json_filterauth_date: str | Unset = UNSET
    if not isinstance(filterauth_date, Unset):
        json_filterauth_date = filterauth_date.isoformat()
    params["filter[auth_date]"] = json_filterauth_date

    json_filterauth_date_min: str | Unset = UNSET
    if not isinstance(filterauth_date_min, Unset):
        json_filterauth_date_min = filterauth_date_min.isoformat()
    params["filter[auth_date.min]"] = json_filterauth_date_min

    json_filterauth_date_max: str | Unset = UNSET
    if not isinstance(filterauth_date_max, Unset):
        json_filterauth_date_max = filterauth_date_max.isoformat()
    params["filter[auth_date.max]"] = json_filterauth_date_max

    json_filterupdated_at: str | Unset = UNSET
    if not isinstance(filterupdated_at, Unset):
        json_filterupdated_at = filterupdated_at.isoformat()
    params["filter[updated_at]"] = json_filterupdated_at

    json_filterupdated_at_min: str | Unset = UNSET
    if not isinstance(filterupdated_at_min, Unset):
        json_filterupdated_at_min = filterupdated_at_min.isoformat()
    params["filter[updated_at.min]"] = json_filterupdated_at_min

    json_filterupdated_at_max: str | Unset = UNSET
    if not isinstance(filterupdated_at_max, Unset):
        json_filterupdated_at_max = filterupdated_at_max.isoformat()
    params["filter[updated_at.max]"] = json_filterupdated_at_max

    json_filtercampus_id: str | Unset = UNSET
    if not isinstance(filtercampus_id, Unset):
        json_filtercampus_id = str(filtercampus_id)
    params["filter[campus.id]"] = json_filtercampus_id

    params["filter[amount]"] = filteramount

    params["filter[amount.min]"] = filteramount_min

    params["filter[amount.max]"] = filteramount_max

    json_filterrecurring_id: str | Unset = UNSET
    if not isinstance(filterrecurring_id, Unset):
        json_filterrecurring_id = str(filterrecurring_id)
    params["filter[recurring.id]"] = json_filterrecurring_id

    json_filtertransfer_id: str | Unset = UNSET
    if not isinstance(filtertransfer_id, Unset):
        json_filtertransfer_id = str(filtertransfer_id)
    params["filter[transfer.id]"] = json_filtertransfer_id

    json_filterinstrument_type: str | Unset
    if isinstance(filterinstrument_type, Unset):
        json_filterinstrument_type = UNSET
    else:
        json_filterinstrument_type = filterinstrument_type

    params["filter[instrument.type]"] = json_filterinstrument_type

    json_filterfrequency: str | Unset
    if isinstance(filterfrequency, Unset):
        json_filterfrequency = UNSET
    else:
        json_filterfrequency = filterfrequency

    params["filter[frequency]"] = json_filterfrequency

    params["filter[search]"] = filtersearch

    json_sort: str | Unset
    if isinstance(sort, Unset):
        json_sort = UNSET
    else:
        json_sort = sort

    params["sort"] = json_sort

    json_include: list[str] | Unset = UNSET
    if not isinstance(include, Unset):
        json_include = []
        for include_item_data in include:
            include_item: str = include_item_data
            json_include.append(include_item)

    params["include"] = json_include

    params["page[number]"] = pagenumber

    params["page[size]"] = pagesize

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/donations",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | GetAllDonationsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAllDonationsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | GetAllDonationsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    filterid: UUID | Unset = UNSET,
    filterorg_key: str | Unset = UNSET,
    filterbatch_id: UUID | Unset = UNSET,
    filterend_user_id: UUID | Unset = UNSET,
    filterfund_id: UUID | Unset = UNSET,
    filterhidden: bool | Unset = UNSET,
    filterstatus: GetAllDonationsFilterstatus | Unset = UNSET,
    filterrefunded: bool | Unset = UNSET,
    filterauth_date: datetime.datetime | Unset = UNSET,
    filterauth_date_min: datetime.datetime | Unset = UNSET,
    filterauth_date_max: datetime.datetime | Unset = UNSET,
    filterupdated_at: datetime.datetime | Unset = UNSET,
    filterupdated_at_min: datetime.datetime | Unset = UNSET,
    filterupdated_at_max: datetime.datetime | Unset = UNSET,
    filtercampus_id: UUID | Unset = UNSET,
    filteramount: int | Unset = UNSET,
    filteramount_min: int | Unset = UNSET,
    filteramount_max: int | Unset = UNSET,
    filterrecurring_id: UUID | Unset = UNSET,
    filtertransfer_id: UUID | Unset = UNSET,
    filterinstrument_type: GetAllDonationsFilterinstrumentTypeType0 | Unset = UNSET,
    filterfrequency: GetAllDonationsFilterfrequencyType0 | Unset = UNSET,
    filtersearch: str | Unset = UNSET,
    sort: GetAllDonationsSortType0 | Unset = UNSET,
    include: list[GetAllDonationsIncludeItem] | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
    collection_total: GetAllDonationsCollectionTotal | Unset = "include",
    collection_stats: GetAllDonationsCollectionStats | Unset = "include",
    accept: GetAllDonationsAccept | Unset = "application/hal+json",
) -> Response[Error | GetAllDonationsResponse200]:
    """List Donations

     Retrieves a list of donations based on the provided filters and pagination parameters.

    Args:
        filterid (UUID | Unset):
        filterorg_key (str | Unset):
        filterbatch_id (UUID | Unset):
        filterend_user_id (UUID | Unset):
        filterfund_id (UUID | Unset):
        filterhidden (bool | Unset):
        filterstatus (GetAllDonationsFilterstatus | Unset):
        filterrefunded (bool | Unset):
        filterauth_date (datetime.datetime | Unset):
        filterauth_date_min (datetime.datetime | Unset):
        filterauth_date_max (datetime.datetime | Unset):
        filterupdated_at (datetime.datetime | Unset):
        filterupdated_at_min (datetime.datetime | Unset):
        filterupdated_at_max (datetime.datetime | Unset):
        filtercampus_id (UUID | Unset):
        filteramount (int | Unset):
        filteramount_min (int | Unset):
        filteramount_max (int | Unset):
        filterrecurring_id (UUID | Unset):
        filtertransfer_id (UUID | Unset):
        filterinstrument_type (GetAllDonationsFilterinstrumentTypeType0 | Unset):
        filterfrequency (GetAllDonationsFilterfrequencyType0 | Unset):
        filtersearch (str | Unset):
        sort (GetAllDonationsSortType0 | Unset):
        include (list[GetAllDonationsIncludeItem] | Unset):
        pagenumber (int | Unset):
        pagesize (int | Unset):
        collection_total (GetAllDonationsCollectionTotal | Unset):  Default: 'include'.
        collection_stats (GetAllDonationsCollectionStats | Unset):  Default: 'include'.
        accept (GetAllDonationsAccept | Unset):  Default: 'application/hal+json'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAllDonationsResponse200]
    """

    kwargs = _get_kwargs(
        filterid=filterid,
        filterorg_key=filterorg_key,
        filterbatch_id=filterbatch_id,
        filterend_user_id=filterend_user_id,
        filterfund_id=filterfund_id,
        filterhidden=filterhidden,
        filterstatus=filterstatus,
        filterrefunded=filterrefunded,
        filterauth_date=filterauth_date,
        filterauth_date_min=filterauth_date_min,
        filterauth_date_max=filterauth_date_max,
        filterupdated_at=filterupdated_at,
        filterupdated_at_min=filterupdated_at_min,
        filterupdated_at_max=filterupdated_at_max,
        filtercampus_id=filtercampus_id,
        filteramount=filteramount,
        filteramount_min=filteramount_min,
        filteramount_max=filteramount_max,
        filterrecurring_id=filterrecurring_id,
        filtertransfer_id=filtertransfer_id,
        filterinstrument_type=filterinstrument_type,
        filterfrequency=filterfrequency,
        filtersearch=filtersearch,
        sort=sort,
        include=include,
        pagenumber=pagenumber,
        pagesize=pagesize,
        collection_total=collection_total,
        collection_stats=collection_stats,
        accept=accept,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    filterid: UUID | Unset = UNSET,
    filterorg_key: str | Unset = UNSET,
    filterbatch_id: UUID | Unset = UNSET,
    filterend_user_id: UUID | Unset = UNSET,
    filterfund_id: UUID | Unset = UNSET,
    filterhidden: bool | Unset = UNSET,
    filterstatus: GetAllDonationsFilterstatus | Unset = UNSET,
    filterrefunded: bool | Unset = UNSET,
    filterauth_date: datetime.datetime | Unset = UNSET,
    filterauth_date_min: datetime.datetime | Unset = UNSET,
    filterauth_date_max: datetime.datetime | Unset = UNSET,
    filterupdated_at: datetime.datetime | Unset = UNSET,
    filterupdated_at_min: datetime.datetime | Unset = UNSET,
    filterupdated_at_max: datetime.datetime | Unset = UNSET,
    filtercampus_id: UUID | Unset = UNSET,
    filteramount: int | Unset = UNSET,
    filteramount_min: int | Unset = UNSET,
    filteramount_max: int | Unset = UNSET,
    filterrecurring_id: UUID | Unset = UNSET,
    filtertransfer_id: UUID | Unset = UNSET,
    filterinstrument_type: GetAllDonationsFilterinstrumentTypeType0 | Unset = UNSET,
    filterfrequency: GetAllDonationsFilterfrequencyType0 | Unset = UNSET,
    filtersearch: str | Unset = UNSET,
    sort: GetAllDonationsSortType0 | Unset = UNSET,
    include: list[GetAllDonationsIncludeItem] | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
    collection_total: GetAllDonationsCollectionTotal | Unset = "include",
    collection_stats: GetAllDonationsCollectionStats | Unset = "include",
    accept: GetAllDonationsAccept | Unset = "application/hal+json",
) -> Error | GetAllDonationsResponse200 | None:
    """List Donations

     Retrieves a list of donations based on the provided filters and pagination parameters.

    Args:
        filterid (UUID | Unset):
        filterorg_key (str | Unset):
        filterbatch_id (UUID | Unset):
        filterend_user_id (UUID | Unset):
        filterfund_id (UUID | Unset):
        filterhidden (bool | Unset):
        filterstatus (GetAllDonationsFilterstatus | Unset):
        filterrefunded (bool | Unset):
        filterauth_date (datetime.datetime | Unset):
        filterauth_date_min (datetime.datetime | Unset):
        filterauth_date_max (datetime.datetime | Unset):
        filterupdated_at (datetime.datetime | Unset):
        filterupdated_at_min (datetime.datetime | Unset):
        filterupdated_at_max (datetime.datetime | Unset):
        filtercampus_id (UUID | Unset):
        filteramount (int | Unset):
        filteramount_min (int | Unset):
        filteramount_max (int | Unset):
        filterrecurring_id (UUID | Unset):
        filtertransfer_id (UUID | Unset):
        filterinstrument_type (GetAllDonationsFilterinstrumentTypeType0 | Unset):
        filterfrequency (GetAllDonationsFilterfrequencyType0 | Unset):
        filtersearch (str | Unset):
        sort (GetAllDonationsSortType0 | Unset):
        include (list[GetAllDonationsIncludeItem] | Unset):
        pagenumber (int | Unset):
        pagesize (int | Unset):
        collection_total (GetAllDonationsCollectionTotal | Unset):  Default: 'include'.
        collection_stats (GetAllDonationsCollectionStats | Unset):  Default: 'include'.
        accept (GetAllDonationsAccept | Unset):  Default: 'application/hal+json'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAllDonationsResponse200
    """

    return sync_detailed(
        client=client,
        filterid=filterid,
        filterorg_key=filterorg_key,
        filterbatch_id=filterbatch_id,
        filterend_user_id=filterend_user_id,
        filterfund_id=filterfund_id,
        filterhidden=filterhidden,
        filterstatus=filterstatus,
        filterrefunded=filterrefunded,
        filterauth_date=filterauth_date,
        filterauth_date_min=filterauth_date_min,
        filterauth_date_max=filterauth_date_max,
        filterupdated_at=filterupdated_at,
        filterupdated_at_min=filterupdated_at_min,
        filterupdated_at_max=filterupdated_at_max,
        filtercampus_id=filtercampus_id,
        filteramount=filteramount,
        filteramount_min=filteramount_min,
        filteramount_max=filteramount_max,
        filterrecurring_id=filterrecurring_id,
        filtertransfer_id=filtertransfer_id,
        filterinstrument_type=filterinstrument_type,
        filterfrequency=filterfrequency,
        filtersearch=filtersearch,
        sort=sort,
        include=include,
        pagenumber=pagenumber,
        pagesize=pagesize,
        collection_total=collection_total,
        collection_stats=collection_stats,
        accept=accept,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    filterid: UUID | Unset = UNSET,
    filterorg_key: str | Unset = UNSET,
    filterbatch_id: UUID | Unset = UNSET,
    filterend_user_id: UUID | Unset = UNSET,
    filterfund_id: UUID | Unset = UNSET,
    filterhidden: bool | Unset = UNSET,
    filterstatus: GetAllDonationsFilterstatus | Unset = UNSET,
    filterrefunded: bool | Unset = UNSET,
    filterauth_date: datetime.datetime | Unset = UNSET,
    filterauth_date_min: datetime.datetime | Unset = UNSET,
    filterauth_date_max: datetime.datetime | Unset = UNSET,
    filterupdated_at: datetime.datetime | Unset = UNSET,
    filterupdated_at_min: datetime.datetime | Unset = UNSET,
    filterupdated_at_max: datetime.datetime | Unset = UNSET,
    filtercampus_id: UUID | Unset = UNSET,
    filteramount: int | Unset = UNSET,
    filteramount_min: int | Unset = UNSET,
    filteramount_max: int | Unset = UNSET,
    filterrecurring_id: UUID | Unset = UNSET,
    filtertransfer_id: UUID | Unset = UNSET,
    filterinstrument_type: GetAllDonationsFilterinstrumentTypeType0 | Unset = UNSET,
    filterfrequency: GetAllDonationsFilterfrequencyType0 | Unset = UNSET,
    filtersearch: str | Unset = UNSET,
    sort: GetAllDonationsSortType0 | Unset = UNSET,
    include: list[GetAllDonationsIncludeItem] | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
    collection_total: GetAllDonationsCollectionTotal | Unset = "include",
    collection_stats: GetAllDonationsCollectionStats | Unset = "include",
    accept: GetAllDonationsAccept | Unset = "application/hal+json",
) -> Response[Error | GetAllDonationsResponse200]:
    """List Donations

     Retrieves a list of donations based on the provided filters and pagination parameters.

    Args:
        filterid (UUID | Unset):
        filterorg_key (str | Unset):
        filterbatch_id (UUID | Unset):
        filterend_user_id (UUID | Unset):
        filterfund_id (UUID | Unset):
        filterhidden (bool | Unset):
        filterstatus (GetAllDonationsFilterstatus | Unset):
        filterrefunded (bool | Unset):
        filterauth_date (datetime.datetime | Unset):
        filterauth_date_min (datetime.datetime | Unset):
        filterauth_date_max (datetime.datetime | Unset):
        filterupdated_at (datetime.datetime | Unset):
        filterupdated_at_min (datetime.datetime | Unset):
        filterupdated_at_max (datetime.datetime | Unset):
        filtercampus_id (UUID | Unset):
        filteramount (int | Unset):
        filteramount_min (int | Unset):
        filteramount_max (int | Unset):
        filterrecurring_id (UUID | Unset):
        filtertransfer_id (UUID | Unset):
        filterinstrument_type (GetAllDonationsFilterinstrumentTypeType0 | Unset):
        filterfrequency (GetAllDonationsFilterfrequencyType0 | Unset):
        filtersearch (str | Unset):
        sort (GetAllDonationsSortType0 | Unset):
        include (list[GetAllDonationsIncludeItem] | Unset):
        pagenumber (int | Unset):
        pagesize (int | Unset):
        collection_total (GetAllDonationsCollectionTotal | Unset):  Default: 'include'.
        collection_stats (GetAllDonationsCollectionStats | Unset):  Default: 'include'.
        accept (GetAllDonationsAccept | Unset):  Default: 'application/hal+json'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetAllDonationsResponse200]
    """

    kwargs = _get_kwargs(
        filterid=filterid,
        filterorg_key=filterorg_key,
        filterbatch_id=filterbatch_id,
        filterend_user_id=filterend_user_id,
        filterfund_id=filterfund_id,
        filterhidden=filterhidden,
        filterstatus=filterstatus,
        filterrefunded=filterrefunded,
        filterauth_date=filterauth_date,
        filterauth_date_min=filterauth_date_min,
        filterauth_date_max=filterauth_date_max,
        filterupdated_at=filterupdated_at,
        filterupdated_at_min=filterupdated_at_min,
        filterupdated_at_max=filterupdated_at_max,
        filtercampus_id=filtercampus_id,
        filteramount=filteramount,
        filteramount_min=filteramount_min,
        filteramount_max=filteramount_max,
        filterrecurring_id=filterrecurring_id,
        filtertransfer_id=filtertransfer_id,
        filterinstrument_type=filterinstrument_type,
        filterfrequency=filterfrequency,
        filtersearch=filtersearch,
        sort=sort,
        include=include,
        pagenumber=pagenumber,
        pagesize=pagesize,
        collection_total=collection_total,
        collection_stats=collection_stats,
        accept=accept,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    filterid: UUID | Unset = UNSET,
    filterorg_key: str | Unset = UNSET,
    filterbatch_id: UUID | Unset = UNSET,
    filterend_user_id: UUID | Unset = UNSET,
    filterfund_id: UUID | Unset = UNSET,
    filterhidden: bool | Unset = UNSET,
    filterstatus: GetAllDonationsFilterstatus | Unset = UNSET,
    filterrefunded: bool | Unset = UNSET,
    filterauth_date: datetime.datetime | Unset = UNSET,
    filterauth_date_min: datetime.datetime | Unset = UNSET,
    filterauth_date_max: datetime.datetime | Unset = UNSET,
    filterupdated_at: datetime.datetime | Unset = UNSET,
    filterupdated_at_min: datetime.datetime | Unset = UNSET,
    filterupdated_at_max: datetime.datetime | Unset = UNSET,
    filtercampus_id: UUID | Unset = UNSET,
    filteramount: int | Unset = UNSET,
    filteramount_min: int | Unset = UNSET,
    filteramount_max: int | Unset = UNSET,
    filterrecurring_id: UUID | Unset = UNSET,
    filtertransfer_id: UUID | Unset = UNSET,
    filterinstrument_type: GetAllDonationsFilterinstrumentTypeType0 | Unset = UNSET,
    filterfrequency: GetAllDonationsFilterfrequencyType0 | Unset = UNSET,
    filtersearch: str | Unset = UNSET,
    sort: GetAllDonationsSortType0 | Unset = UNSET,
    include: list[GetAllDonationsIncludeItem] | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
    collection_total: GetAllDonationsCollectionTotal | Unset = "include",
    collection_stats: GetAllDonationsCollectionStats | Unset = "include",
    accept: GetAllDonationsAccept | Unset = "application/hal+json",
) -> Error | GetAllDonationsResponse200 | None:
    """List Donations

     Retrieves a list of donations based on the provided filters and pagination parameters.

    Args:
        filterid (UUID | Unset):
        filterorg_key (str | Unset):
        filterbatch_id (UUID | Unset):
        filterend_user_id (UUID | Unset):
        filterfund_id (UUID | Unset):
        filterhidden (bool | Unset):
        filterstatus (GetAllDonationsFilterstatus | Unset):
        filterrefunded (bool | Unset):
        filterauth_date (datetime.datetime | Unset):
        filterauth_date_min (datetime.datetime | Unset):
        filterauth_date_max (datetime.datetime | Unset):
        filterupdated_at (datetime.datetime | Unset):
        filterupdated_at_min (datetime.datetime | Unset):
        filterupdated_at_max (datetime.datetime | Unset):
        filtercampus_id (UUID | Unset):
        filteramount (int | Unset):
        filteramount_min (int | Unset):
        filteramount_max (int | Unset):
        filterrecurring_id (UUID | Unset):
        filtertransfer_id (UUID | Unset):
        filterinstrument_type (GetAllDonationsFilterinstrumentTypeType0 | Unset):
        filterfrequency (GetAllDonationsFilterfrequencyType0 | Unset):
        filtersearch (str | Unset):
        sort (GetAllDonationsSortType0 | Unset):
        include (list[GetAllDonationsIncludeItem] | Unset):
        pagenumber (int | Unset):
        pagesize (int | Unset):
        collection_total (GetAllDonationsCollectionTotal | Unset):  Default: 'include'.
        collection_stats (GetAllDonationsCollectionStats | Unset):  Default: 'include'.
        accept (GetAllDonationsAccept | Unset):  Default: 'application/hal+json'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetAllDonationsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            filterid=filterid,
            filterorg_key=filterorg_key,
            filterbatch_id=filterbatch_id,
            filterend_user_id=filterend_user_id,
            filterfund_id=filterfund_id,
            filterhidden=filterhidden,
            filterstatus=filterstatus,
            filterrefunded=filterrefunded,
            filterauth_date=filterauth_date,
            filterauth_date_min=filterauth_date_min,
            filterauth_date_max=filterauth_date_max,
            filterupdated_at=filterupdated_at,
            filterupdated_at_min=filterupdated_at_min,
            filterupdated_at_max=filterupdated_at_max,
            filtercampus_id=filtercampus_id,
            filteramount=filteramount,
            filteramount_min=filteramount_min,
            filteramount_max=filteramount_max,
            filterrecurring_id=filterrecurring_id,
            filtertransfer_id=filtertransfer_id,
            filterinstrument_type=filterinstrument_type,
            filterfrequency=filterfrequency,
            filtersearch=filtersearch,
            sort=sort,
            include=include,
            pagenumber=pagenumber,
            pagesize=pagesize,
            collection_total=collection_total,
            collection_stats=collection_stats,
            accept=accept,
        )
    ).parsed
