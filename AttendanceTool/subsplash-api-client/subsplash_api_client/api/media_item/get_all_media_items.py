import datetime
from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_all_media_items_filterbroadcast_status import (
    GetAllMediaItemsFilterbroadcastStatus,
)
from ...models.get_all_media_items_filterstatus import (
    GetAllMediaItemsFilterstatus,
)
from ...models.get_all_media_items_filterunlisted_type_0 import (
    GetAllMediaItemsFilterunlistedType0,
)
from ...models.get_all_media_items_include_item import (
    GetAllMediaItemsIncludeItem,
)
from ...models.get_all_media_items_response_200 import GetAllMediaItemsResponse200
from ...models.get_all_media_items_sort_type_0 import GetAllMediaItemsSortType0
from ...models.get_all_media_items_sort_type_1 import GetAllMediaItemsSortType1
from ...models.get_all_media_items_sort_type_2 import GetAllMediaItemsSortType2
from ...models.get_all_media_items_sort_type_3 import GetAllMediaItemsSortType3
from ...models.get_all_media_items_sort_type_4 import GetAllMediaItemsSortType4
from ...models.get_all_media_items_sort_type_5 import GetAllMediaItemsSortType5
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    filterid: UUID | Unset = UNSET,
    filterapp_key: str | Unset = UNSET,
    filtertitle: str | Unset = UNSET,
    filterspeaker: str | Unset = UNSET,
    filterposition: int | Unset = UNSET,
    filtershort_code: str | Unset = UNSET,
    filtervideo: UUID | Unset = UNSET,
    filteraudio: UUID | Unset = UNSET,
    filterweb_video_button_url: str | Unset = UNSET,
    filtermedia_series: UUID | Unset = UNSET,
    filterauto_publish: bool | Unset = UNSET,
    filterstatus: GetAllMediaItemsFilterstatus | Unset = UNSET,
    filterpublished_at: datetime.datetime | Unset = UNSET,
    filterpublished_at_min: datetime.datetime | Unset = UNSET,
    filterpublished_at_max: datetime.datetime | Unset = UNSET,
    filtercreated_at: datetime.datetime | Unset = UNSET,
    filtercreated_at_min: datetime.datetime | Unset = UNSET,
    filtercreated_at_max: datetime.datetime | Unset = UNSET,
    filterupdated_at: datetime.datetime | Unset = UNSET,
    filterupdated_at_min: datetime.datetime | Unset = UNSET,
    filterupdated_at_max: datetime.datetime | Unset = UNSET,
    filtermedia_series_legacy_series_list_id: int | Unset = UNSET,
    filterlegacy_id: int | Unset = UNSET,
    filterexternal_id: str | Unset = UNSET,
    filterunlisted: GetAllMediaItemsFilterunlistedType0 | Unset = UNSET,
    sort: GetAllMediaItemsSortType0
    | GetAllMediaItemsSortType1
    | GetAllMediaItemsSortType2
    | GetAllMediaItemsSortType3
    | GetAllMediaItemsSortType4
    | GetAllMediaItemsSortType5
    | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
    include: list[GetAllMediaItemsIncludeItem] | Unset = UNSET,
    filterbroadcast_id: UUID | Unset = UNSET,
    filterbroadcast_status: GetAllMediaItemsFilterbroadcastStatus | Unset = UNSET,
    filterbroadcast_start_at: int | Unset = UNSET,
    filterbroadcast_end_at: int | Unset = UNSET,
    filterupcoming_live: bool | Unset = UNSET,
    filterlive_template_id: UUID | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_filterid: str | Unset = UNSET
    if not isinstance(filterid, Unset):
        json_filterid = str(filterid)
    params["filter[id]"] = json_filterid

    params["filter[app_key]"] = filterapp_key

    params["filter[title]"] = filtertitle

    params["filter[speaker]"] = filterspeaker

    params["filter[position]"] = filterposition

    params["filter[short_code]"] = filtershort_code

    json_filtervideo: str | Unset = UNSET
    if not isinstance(filtervideo, Unset):
        json_filtervideo = str(filtervideo)
    params["filter[video]"] = json_filtervideo

    json_filteraudio: str | Unset = UNSET
    if not isinstance(filteraudio, Unset):
        json_filteraudio = str(filteraudio)
    params["filter[audio]"] = json_filteraudio

    params["filter[web_video_button_url]"] = filterweb_video_button_url

    json_filtermedia_series: str | Unset = UNSET
    if not isinstance(filtermedia_series, Unset):
        json_filtermedia_series = str(filtermedia_series)
    params["filter[media_series]"] = json_filtermedia_series

    params["filter[auto_publish]"] = filterauto_publish

    json_filterstatus: str | Unset = UNSET
    if not isinstance(filterstatus, Unset):
        json_filterstatus = filterstatus

    params["filter[status]"] = json_filterstatus

    json_filterpublished_at: str | Unset = UNSET
    if not isinstance(filterpublished_at, Unset):
        json_filterpublished_at = filterpublished_at.isoformat()
    params["filter[published_at]"] = json_filterpublished_at

    json_filterpublished_at_min: str | Unset = UNSET
    if not isinstance(filterpublished_at_min, Unset):
        json_filterpublished_at_min = filterpublished_at_min.isoformat()
    params["filter[published_at.min]"] = json_filterpublished_at_min

    json_filterpublished_at_max: str | Unset = UNSET
    if not isinstance(filterpublished_at_max, Unset):
        json_filterpublished_at_max = filterpublished_at_max.isoformat()
    params["filter[published_at.max]"] = json_filterpublished_at_max

    json_filtercreated_at: str | Unset = UNSET
    if not isinstance(filtercreated_at, Unset):
        json_filtercreated_at = filtercreated_at.isoformat()
    params["filter[created_at]"] = json_filtercreated_at

    json_filtercreated_at_min: str | Unset = UNSET
    if not isinstance(filtercreated_at_min, Unset):
        json_filtercreated_at_min = filtercreated_at_min.isoformat()
    params["filter[created_at.min]"] = json_filtercreated_at_min

    json_filtercreated_at_max: str | Unset = UNSET
    if not isinstance(filtercreated_at_max, Unset):
        json_filtercreated_at_max = filtercreated_at_max.isoformat()
    params["filter[created_at.max]"] = json_filtercreated_at_max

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

    params["filter[media_series.legacy_series_list_id]"] = filtermedia_series_legacy_series_list_id

    params["filter[legacy_id]"] = filterlegacy_id

    params["filter[external_id]"] = filterexternal_id

    json_filterunlisted: str | Unset
    if isinstance(filterunlisted, Unset):
        json_filterunlisted = UNSET
    else:
        json_filterunlisted = filterunlisted

    params["filter[unlisted]"] = json_filterunlisted

    json_sort: str | Unset
    if isinstance(sort, Unset):
        json_sort = UNSET
    elif isinstance(sort, str):
        json_sort = sort
    elif isinstance(sort, str):
        json_sort = sort
    elif isinstance(sort, str):
        json_sort = sort
    elif isinstance(sort, str):
        json_sort = sort
    elif isinstance(sort, str):
        json_sort = sort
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

    json_filterbroadcast_id: str | Unset = UNSET
    if not isinstance(filterbroadcast_id, Unset):
        json_filterbroadcast_id = str(filterbroadcast_id)
    params["filter[broadcast.id]"] = json_filterbroadcast_id

    json_filterbroadcast_status: str | Unset = UNSET
    if not isinstance(filterbroadcast_status, Unset):
        json_filterbroadcast_status = filterbroadcast_status

    params["filter[broadcast.status]"] = json_filterbroadcast_status

    params["filter[broadcast.start_at]"] = filterbroadcast_start_at

    params["filter[broadcast.end_at]"] = filterbroadcast_end_at

    params["filter[upcoming_live]"] = filterupcoming_live

    json_filterlive_template_id: str | Unset = UNSET
    if not isinstance(filterlive_template_id, Unset):
        json_filterlive_template_id = str(filterlive_template_id)
    params["filter[live-template.id]"] = json_filterlive_template_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/media/v1/media-items",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | GetAllMediaItemsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAllMediaItemsResponse200.from_dict(response.json())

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
) -> Response[ErrorResponse | GetAllMediaItemsResponse200]:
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
    filterapp_key: str | Unset = UNSET,
    filtertitle: str | Unset = UNSET,
    filterspeaker: str | Unset = UNSET,
    filterposition: int | Unset = UNSET,
    filtershort_code: str | Unset = UNSET,
    filtervideo: UUID | Unset = UNSET,
    filteraudio: UUID | Unset = UNSET,
    filterweb_video_button_url: str | Unset = UNSET,
    filtermedia_series: UUID | Unset = UNSET,
    filterauto_publish: bool | Unset = UNSET,
    filterstatus: GetAllMediaItemsFilterstatus | Unset = UNSET,
    filterpublished_at: datetime.datetime | Unset = UNSET,
    filterpublished_at_min: datetime.datetime | Unset = UNSET,
    filterpublished_at_max: datetime.datetime | Unset = UNSET,
    filtercreated_at: datetime.datetime | Unset = UNSET,
    filtercreated_at_min: datetime.datetime | Unset = UNSET,
    filtercreated_at_max: datetime.datetime | Unset = UNSET,
    filterupdated_at: datetime.datetime | Unset = UNSET,
    filterupdated_at_min: datetime.datetime | Unset = UNSET,
    filterupdated_at_max: datetime.datetime | Unset = UNSET,
    filtermedia_series_legacy_series_list_id: int | Unset = UNSET,
    filterlegacy_id: int | Unset = UNSET,
    filterexternal_id: str | Unset = UNSET,
    filterunlisted: GetAllMediaItemsFilterunlistedType0 | Unset = UNSET,
    sort: GetAllMediaItemsSortType0
    | GetAllMediaItemsSortType1
    | GetAllMediaItemsSortType2
    | GetAllMediaItemsSortType3
    | GetAllMediaItemsSortType4
    | GetAllMediaItemsSortType5
    | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
    include: list[GetAllMediaItemsIncludeItem] | Unset = UNSET,
    filterbroadcast_id: UUID | Unset = UNSET,
    filterbroadcast_status: GetAllMediaItemsFilterbroadcastStatus | Unset = UNSET,
    filterbroadcast_start_at: int | Unset = UNSET,
    filterbroadcast_end_at: int | Unset = UNSET,
    filterupcoming_live: bool | Unset = UNSET,
    filterlive_template_id: UUID | Unset = UNSET,
) -> Response[ErrorResponse | GetAllMediaItemsResponse200]:
    """List MediaItems

    Args:
        filterid (UUID | Unset):
        filterapp_key (str | Unset):
        filtertitle (str | Unset):
        filterspeaker (str | Unset):
        filterposition (int | Unset):
        filtershort_code (str | Unset):
        filtervideo (UUID | Unset):
        filteraudio (UUID | Unset):
        filterweb_video_button_url (str | Unset):
        filtermedia_series (UUID | Unset):
        filterauto_publish (bool | Unset):
        filterstatus (GetAllMediaItemsFilterstatus | Unset):
        filterpublished_at (datetime.datetime | Unset):
        filterpublished_at_min (datetime.datetime | Unset):
        filterpublished_at_max (datetime.datetime | Unset):
        filtercreated_at (datetime.datetime | Unset):
        filtercreated_at_min (datetime.datetime | Unset):
        filtercreated_at_max (datetime.datetime | Unset):
        filterupdated_at (datetime.datetime | Unset):
        filterupdated_at_min (datetime.datetime | Unset):
        filterupdated_at_max (datetime.datetime | Unset):
        filtermedia_series_legacy_series_list_id (int | Unset):
        filterlegacy_id (int | Unset):
        filterexternal_id (str | Unset):
        filterunlisted (GetAllMediaItemsFilterunlistedType0 | Unset):
        sort (GetAllMediaItemsSortType0 | GetAllMediaItemsSortType1 | GetAllMediaItemsSortType2 |
            GetAllMediaItemsSortType3 | GetAllMediaItemsSortType4 | GetAllMediaItemsSortType5 |
            Unset):
        pagenumber (int | Unset):
        pagesize (int | Unset):
        include (list[GetAllMediaItemsIncludeItem] | Unset):
        filterbroadcast_id (UUID | Unset):
        filterbroadcast_status (GetAllMediaItemsFilterbroadcastStatus | Unset):
        filterbroadcast_start_at (int | Unset):
        filterbroadcast_end_at (int | Unset):
        filterupcoming_live (bool | Unset):
        filterlive_template_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetAllMediaItemsResponse200]
    """

    kwargs = _get_kwargs(
        filterid=filterid,
        filterapp_key=filterapp_key,
        filtertitle=filtertitle,
        filterspeaker=filterspeaker,
        filterposition=filterposition,
        filtershort_code=filtershort_code,
        filtervideo=filtervideo,
        filteraudio=filteraudio,
        filterweb_video_button_url=filterweb_video_button_url,
        filtermedia_series=filtermedia_series,
        filterauto_publish=filterauto_publish,
        filterstatus=filterstatus,
        filterpublished_at=filterpublished_at,
        filterpublished_at_min=filterpublished_at_min,
        filterpublished_at_max=filterpublished_at_max,
        filtercreated_at=filtercreated_at,
        filtercreated_at_min=filtercreated_at_min,
        filtercreated_at_max=filtercreated_at_max,
        filterupdated_at=filterupdated_at,
        filterupdated_at_min=filterupdated_at_min,
        filterupdated_at_max=filterupdated_at_max,
        filtermedia_series_legacy_series_list_id=filtermedia_series_legacy_series_list_id,
        filterlegacy_id=filterlegacy_id,
        filterexternal_id=filterexternal_id,
        filterunlisted=filterunlisted,
        sort=sort,
        pagenumber=pagenumber,
        pagesize=pagesize,
        include=include,
        filterbroadcast_id=filterbroadcast_id,
        filterbroadcast_status=filterbroadcast_status,
        filterbroadcast_start_at=filterbroadcast_start_at,
        filterbroadcast_end_at=filterbroadcast_end_at,
        filterupcoming_live=filterupcoming_live,
        filterlive_template_id=filterlive_template_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    filterid: UUID | Unset = UNSET,
    filterapp_key: str | Unset = UNSET,
    filtertitle: str | Unset = UNSET,
    filterspeaker: str | Unset = UNSET,
    filterposition: int | Unset = UNSET,
    filtershort_code: str | Unset = UNSET,
    filtervideo: UUID | Unset = UNSET,
    filteraudio: UUID | Unset = UNSET,
    filterweb_video_button_url: str | Unset = UNSET,
    filtermedia_series: UUID | Unset = UNSET,
    filterauto_publish: bool | Unset = UNSET,
    filterstatus: GetAllMediaItemsFilterstatus | Unset = UNSET,
    filterpublished_at: datetime.datetime | Unset = UNSET,
    filterpublished_at_min: datetime.datetime | Unset = UNSET,
    filterpublished_at_max: datetime.datetime | Unset = UNSET,
    filtercreated_at: datetime.datetime | Unset = UNSET,
    filtercreated_at_min: datetime.datetime | Unset = UNSET,
    filtercreated_at_max: datetime.datetime | Unset = UNSET,
    filterupdated_at: datetime.datetime | Unset = UNSET,
    filterupdated_at_min: datetime.datetime | Unset = UNSET,
    filterupdated_at_max: datetime.datetime | Unset = UNSET,
    filtermedia_series_legacy_series_list_id: int | Unset = UNSET,
    filterlegacy_id: int | Unset = UNSET,
    filterexternal_id: str | Unset = UNSET,
    filterunlisted: GetAllMediaItemsFilterunlistedType0 | Unset = UNSET,
    sort: GetAllMediaItemsSortType0
    | GetAllMediaItemsSortType1
    | GetAllMediaItemsSortType2
    | GetAllMediaItemsSortType3
    | GetAllMediaItemsSortType4
    | GetAllMediaItemsSortType5
    | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
    include: list[GetAllMediaItemsIncludeItem] | Unset = UNSET,
    filterbroadcast_id: UUID | Unset = UNSET,
    filterbroadcast_status: GetAllMediaItemsFilterbroadcastStatus | Unset = UNSET,
    filterbroadcast_start_at: int | Unset = UNSET,
    filterbroadcast_end_at: int | Unset = UNSET,
    filterupcoming_live: bool | Unset = UNSET,
    filterlive_template_id: UUID | Unset = UNSET,
) -> ErrorResponse | GetAllMediaItemsResponse200 | None:
    """List MediaItems

    Args:
        filterid (UUID | Unset):
        filterapp_key (str | Unset):
        filtertitle (str | Unset):
        filterspeaker (str | Unset):
        filterposition (int | Unset):
        filtershort_code (str | Unset):
        filtervideo (UUID | Unset):
        filteraudio (UUID | Unset):
        filterweb_video_button_url (str | Unset):
        filtermedia_series (UUID | Unset):
        filterauto_publish (bool | Unset):
        filterstatus (GetAllMediaItemsFilterstatus | Unset):
        filterpublished_at (datetime.datetime | Unset):
        filterpublished_at_min (datetime.datetime | Unset):
        filterpublished_at_max (datetime.datetime | Unset):
        filtercreated_at (datetime.datetime | Unset):
        filtercreated_at_min (datetime.datetime | Unset):
        filtercreated_at_max (datetime.datetime | Unset):
        filterupdated_at (datetime.datetime | Unset):
        filterupdated_at_min (datetime.datetime | Unset):
        filterupdated_at_max (datetime.datetime | Unset):
        filtermedia_series_legacy_series_list_id (int | Unset):
        filterlegacy_id (int | Unset):
        filterexternal_id (str | Unset):
        filterunlisted (GetAllMediaItemsFilterunlistedType0 | Unset):
        sort (GetAllMediaItemsSortType0 | GetAllMediaItemsSortType1 | GetAllMediaItemsSortType2 |
            GetAllMediaItemsSortType3 | GetAllMediaItemsSortType4 | GetAllMediaItemsSortType5 |
            Unset):
        pagenumber (int | Unset):
        pagesize (int | Unset):
        include (list[GetAllMediaItemsIncludeItem] | Unset):
        filterbroadcast_id (UUID | Unset):
        filterbroadcast_status (GetAllMediaItemsFilterbroadcastStatus | Unset):
        filterbroadcast_start_at (int | Unset):
        filterbroadcast_end_at (int | Unset):
        filterupcoming_live (bool | Unset):
        filterlive_template_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetAllMediaItemsResponse200
    """

    return sync_detailed(
        client=client,
        filterid=filterid,
        filterapp_key=filterapp_key,
        filtertitle=filtertitle,
        filterspeaker=filterspeaker,
        filterposition=filterposition,
        filtershort_code=filtershort_code,
        filtervideo=filtervideo,
        filteraudio=filteraudio,
        filterweb_video_button_url=filterweb_video_button_url,
        filtermedia_series=filtermedia_series,
        filterauto_publish=filterauto_publish,
        filterstatus=filterstatus,
        filterpublished_at=filterpublished_at,
        filterpublished_at_min=filterpublished_at_min,
        filterpublished_at_max=filterpublished_at_max,
        filtercreated_at=filtercreated_at,
        filtercreated_at_min=filtercreated_at_min,
        filtercreated_at_max=filtercreated_at_max,
        filterupdated_at=filterupdated_at,
        filterupdated_at_min=filterupdated_at_min,
        filterupdated_at_max=filterupdated_at_max,
        filtermedia_series_legacy_series_list_id=filtermedia_series_legacy_series_list_id,
        filterlegacy_id=filterlegacy_id,
        filterexternal_id=filterexternal_id,
        filterunlisted=filterunlisted,
        sort=sort,
        pagenumber=pagenumber,
        pagesize=pagesize,
        include=include,
        filterbroadcast_id=filterbroadcast_id,
        filterbroadcast_status=filterbroadcast_status,
        filterbroadcast_start_at=filterbroadcast_start_at,
        filterbroadcast_end_at=filterbroadcast_end_at,
        filterupcoming_live=filterupcoming_live,
        filterlive_template_id=filterlive_template_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    filterid: UUID | Unset = UNSET,
    filterapp_key: str | Unset = UNSET,
    filtertitle: str | Unset = UNSET,
    filterspeaker: str | Unset = UNSET,
    filterposition: int | Unset = UNSET,
    filtershort_code: str | Unset = UNSET,
    filtervideo: UUID | Unset = UNSET,
    filteraudio: UUID | Unset = UNSET,
    filterweb_video_button_url: str | Unset = UNSET,
    filtermedia_series: UUID | Unset = UNSET,
    filterauto_publish: bool | Unset = UNSET,
    filterstatus: GetAllMediaItemsFilterstatus | Unset = UNSET,
    filterpublished_at: datetime.datetime | Unset = UNSET,
    filterpublished_at_min: datetime.datetime | Unset = UNSET,
    filterpublished_at_max: datetime.datetime | Unset = UNSET,
    filtercreated_at: datetime.datetime | Unset = UNSET,
    filtercreated_at_min: datetime.datetime | Unset = UNSET,
    filtercreated_at_max: datetime.datetime | Unset = UNSET,
    filterupdated_at: datetime.datetime | Unset = UNSET,
    filterupdated_at_min: datetime.datetime | Unset = UNSET,
    filterupdated_at_max: datetime.datetime | Unset = UNSET,
    filtermedia_series_legacy_series_list_id: int | Unset = UNSET,
    filterlegacy_id: int | Unset = UNSET,
    filterexternal_id: str | Unset = UNSET,
    filterunlisted: GetAllMediaItemsFilterunlistedType0 | Unset = UNSET,
    sort: GetAllMediaItemsSortType0
    | GetAllMediaItemsSortType1
    | GetAllMediaItemsSortType2
    | GetAllMediaItemsSortType3
    | GetAllMediaItemsSortType4
    | GetAllMediaItemsSortType5
    | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
    include: list[GetAllMediaItemsIncludeItem] | Unset = UNSET,
    filterbroadcast_id: UUID | Unset = UNSET,
    filterbroadcast_status: GetAllMediaItemsFilterbroadcastStatus | Unset = UNSET,
    filterbroadcast_start_at: int | Unset = UNSET,
    filterbroadcast_end_at: int | Unset = UNSET,
    filterupcoming_live: bool | Unset = UNSET,
    filterlive_template_id: UUID | Unset = UNSET,
) -> Response[ErrorResponse | GetAllMediaItemsResponse200]:
    """List MediaItems

    Args:
        filterid (UUID | Unset):
        filterapp_key (str | Unset):
        filtertitle (str | Unset):
        filterspeaker (str | Unset):
        filterposition (int | Unset):
        filtershort_code (str | Unset):
        filtervideo (UUID | Unset):
        filteraudio (UUID | Unset):
        filterweb_video_button_url (str | Unset):
        filtermedia_series (UUID | Unset):
        filterauto_publish (bool | Unset):
        filterstatus (GetAllMediaItemsFilterstatus | Unset):
        filterpublished_at (datetime.datetime | Unset):
        filterpublished_at_min (datetime.datetime | Unset):
        filterpublished_at_max (datetime.datetime | Unset):
        filtercreated_at (datetime.datetime | Unset):
        filtercreated_at_min (datetime.datetime | Unset):
        filtercreated_at_max (datetime.datetime | Unset):
        filterupdated_at (datetime.datetime | Unset):
        filterupdated_at_min (datetime.datetime | Unset):
        filterupdated_at_max (datetime.datetime | Unset):
        filtermedia_series_legacy_series_list_id (int | Unset):
        filterlegacy_id (int | Unset):
        filterexternal_id (str | Unset):
        filterunlisted (GetAllMediaItemsFilterunlistedType0 | Unset):
        sort (GetAllMediaItemsSortType0 | GetAllMediaItemsSortType1 | GetAllMediaItemsSortType2 |
            GetAllMediaItemsSortType3 | GetAllMediaItemsSortType4 | GetAllMediaItemsSortType5 |
            Unset):
        pagenumber (int | Unset):
        pagesize (int | Unset):
        include (list[GetAllMediaItemsIncludeItem] | Unset):
        filterbroadcast_id (UUID | Unset):
        filterbroadcast_status (GetAllMediaItemsFilterbroadcastStatus | Unset):
        filterbroadcast_start_at (int | Unset):
        filterbroadcast_end_at (int | Unset):
        filterupcoming_live (bool | Unset):
        filterlive_template_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetAllMediaItemsResponse200]
    """

    kwargs = _get_kwargs(
        filterid=filterid,
        filterapp_key=filterapp_key,
        filtertitle=filtertitle,
        filterspeaker=filterspeaker,
        filterposition=filterposition,
        filtershort_code=filtershort_code,
        filtervideo=filtervideo,
        filteraudio=filteraudio,
        filterweb_video_button_url=filterweb_video_button_url,
        filtermedia_series=filtermedia_series,
        filterauto_publish=filterauto_publish,
        filterstatus=filterstatus,
        filterpublished_at=filterpublished_at,
        filterpublished_at_min=filterpublished_at_min,
        filterpublished_at_max=filterpublished_at_max,
        filtercreated_at=filtercreated_at,
        filtercreated_at_min=filtercreated_at_min,
        filtercreated_at_max=filtercreated_at_max,
        filterupdated_at=filterupdated_at,
        filterupdated_at_min=filterupdated_at_min,
        filterupdated_at_max=filterupdated_at_max,
        filtermedia_series_legacy_series_list_id=filtermedia_series_legacy_series_list_id,
        filterlegacy_id=filterlegacy_id,
        filterexternal_id=filterexternal_id,
        filterunlisted=filterunlisted,
        sort=sort,
        pagenumber=pagenumber,
        pagesize=pagesize,
        include=include,
        filterbroadcast_id=filterbroadcast_id,
        filterbroadcast_status=filterbroadcast_status,
        filterbroadcast_start_at=filterbroadcast_start_at,
        filterbroadcast_end_at=filterbroadcast_end_at,
        filterupcoming_live=filterupcoming_live,
        filterlive_template_id=filterlive_template_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    filterid: UUID | Unset = UNSET,
    filterapp_key: str | Unset = UNSET,
    filtertitle: str | Unset = UNSET,
    filterspeaker: str | Unset = UNSET,
    filterposition: int | Unset = UNSET,
    filtershort_code: str | Unset = UNSET,
    filtervideo: UUID | Unset = UNSET,
    filteraudio: UUID | Unset = UNSET,
    filterweb_video_button_url: str | Unset = UNSET,
    filtermedia_series: UUID | Unset = UNSET,
    filterauto_publish: bool | Unset = UNSET,
    filterstatus: GetAllMediaItemsFilterstatus | Unset = UNSET,
    filterpublished_at: datetime.datetime | Unset = UNSET,
    filterpublished_at_min: datetime.datetime | Unset = UNSET,
    filterpublished_at_max: datetime.datetime | Unset = UNSET,
    filtercreated_at: datetime.datetime | Unset = UNSET,
    filtercreated_at_min: datetime.datetime | Unset = UNSET,
    filtercreated_at_max: datetime.datetime | Unset = UNSET,
    filterupdated_at: datetime.datetime | Unset = UNSET,
    filterupdated_at_min: datetime.datetime | Unset = UNSET,
    filterupdated_at_max: datetime.datetime | Unset = UNSET,
    filtermedia_series_legacy_series_list_id: int | Unset = UNSET,
    filterlegacy_id: int | Unset = UNSET,
    filterexternal_id: str | Unset = UNSET,
    filterunlisted: GetAllMediaItemsFilterunlistedType0 | Unset = UNSET,
    sort: GetAllMediaItemsSortType0
    | GetAllMediaItemsSortType1
    | GetAllMediaItemsSortType2
    | GetAllMediaItemsSortType3
    | GetAllMediaItemsSortType4
    | GetAllMediaItemsSortType5
    | Unset = UNSET,
    pagenumber: int | Unset = UNSET,
    pagesize: int | Unset = UNSET,
    include: list[GetAllMediaItemsIncludeItem] | Unset = UNSET,
    filterbroadcast_id: UUID | Unset = UNSET,
    filterbroadcast_status: GetAllMediaItemsFilterbroadcastStatus | Unset = UNSET,
    filterbroadcast_start_at: int | Unset = UNSET,
    filterbroadcast_end_at: int | Unset = UNSET,
    filterupcoming_live: bool | Unset = UNSET,
    filterlive_template_id: UUID | Unset = UNSET,
) -> ErrorResponse | GetAllMediaItemsResponse200 | None:
    """List MediaItems

    Args:
        filterid (UUID | Unset):
        filterapp_key (str | Unset):
        filtertitle (str | Unset):
        filterspeaker (str | Unset):
        filterposition (int | Unset):
        filtershort_code (str | Unset):
        filtervideo (UUID | Unset):
        filteraudio (UUID | Unset):
        filterweb_video_button_url (str | Unset):
        filtermedia_series (UUID | Unset):
        filterauto_publish (bool | Unset):
        filterstatus (GetAllMediaItemsFilterstatus | Unset):
        filterpublished_at (datetime.datetime | Unset):
        filterpublished_at_min (datetime.datetime | Unset):
        filterpublished_at_max (datetime.datetime | Unset):
        filtercreated_at (datetime.datetime | Unset):
        filtercreated_at_min (datetime.datetime | Unset):
        filtercreated_at_max (datetime.datetime | Unset):
        filterupdated_at (datetime.datetime | Unset):
        filterupdated_at_min (datetime.datetime | Unset):
        filterupdated_at_max (datetime.datetime | Unset):
        filtermedia_series_legacy_series_list_id (int | Unset):
        filterlegacy_id (int | Unset):
        filterexternal_id (str | Unset):
        filterunlisted (GetAllMediaItemsFilterunlistedType0 | Unset):
        sort (GetAllMediaItemsSortType0 | GetAllMediaItemsSortType1 | GetAllMediaItemsSortType2 |
            GetAllMediaItemsSortType3 | GetAllMediaItemsSortType4 | GetAllMediaItemsSortType5 |
            Unset):
        pagenumber (int | Unset):
        pagesize (int | Unset):
        include (list[GetAllMediaItemsIncludeItem] | Unset):
        filterbroadcast_id (UUID | Unset):
        filterbroadcast_status (GetAllMediaItemsFilterbroadcastStatus | Unset):
        filterbroadcast_start_at (int | Unset):
        filterbroadcast_end_at (int | Unset):
        filterupcoming_live (bool | Unset):
        filterlive_template_id (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetAllMediaItemsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            filterid=filterid,
            filterapp_key=filterapp_key,
            filtertitle=filtertitle,
            filterspeaker=filterspeaker,
            filterposition=filterposition,
            filtershort_code=filtershort_code,
            filtervideo=filtervideo,
            filteraudio=filteraudio,
            filterweb_video_button_url=filterweb_video_button_url,
            filtermedia_series=filtermedia_series,
            filterauto_publish=filterauto_publish,
            filterstatus=filterstatus,
            filterpublished_at=filterpublished_at,
            filterpublished_at_min=filterpublished_at_min,
            filterpublished_at_max=filterpublished_at_max,
            filtercreated_at=filtercreated_at,
            filtercreated_at_min=filtercreated_at_min,
            filtercreated_at_max=filtercreated_at_max,
            filterupdated_at=filterupdated_at,
            filterupdated_at_min=filterupdated_at_min,
            filterupdated_at_max=filterupdated_at_max,
            filtermedia_series_legacy_series_list_id=filtermedia_series_legacy_series_list_id,
            filterlegacy_id=filterlegacy_id,
            filterexternal_id=filterexternal_id,
            filterunlisted=filterunlisted,
            sort=sort,
            pagenumber=pagenumber,
            pagesize=pagesize,
            include=include,
            filterbroadcast_id=filterbroadcast_id,
            filterbroadcast_status=filterbroadcast_status,
            filterbroadcast_start_at=filterbroadcast_start_at,
            filterbroadcast_end_at=filterbroadcast_end_at,
            filterupcoming_live=filterupcoming_live,
            filterlive_template_id=filterlive_template_id,
        )
    ).parsed
