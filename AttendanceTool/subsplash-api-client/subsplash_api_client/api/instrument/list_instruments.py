from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_instruments_fields import ListInstrumentsFields
from ...models.list_instruments_include_item import ListInstrumentsIncludeItem
from ...models.list_instruments_page import ListInstrumentsPage
from ...models.list_instruments_sort_type_0 import ListInstrumentsSortType0
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    page: ListInstrumentsPage | Unset = UNSET,
    sort: ListInstrumentsSortType0 | Unset = "-created_at",
    filterid: UUID | Unset = UNSET,
    filterapp_key: str | Unset = UNSET,
    filterexternal_id: str | Unset = UNSET,
    filterend_user_id: UUID | Unset = UNSET,
    filterone_time: bool | Unset = UNSET,
    fields: ListInstrumentsFields | Unset = UNSET,
    include: list[ListInstrumentsIncludeItem] | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_page: dict[str, Any] | Unset = UNSET
    if not isinstance(page, Unset):
        json_page = page.to_dict()
    if not isinstance(json_page, Unset):
        params.update(json_page)

    json_sort: str | Unset
    if isinstance(sort, Unset):
        json_sort = UNSET
    else:
        json_sort = sort

    params["sort"] = json_sort

    json_filterid: str | Unset = UNSET
    if not isinstance(filterid, Unset):
        json_filterid = str(filterid)
    params["filter[id]"] = json_filterid

    params["filter[app_key]"] = filterapp_key

    params["filter[external_id]"] = filterexternal_id

    json_filterend_user_id: str | Unset = UNSET
    if not isinstance(filterend_user_id, Unset):
        json_filterend_user_id = str(filterend_user_id)
    params["filter[end-user.id]"] = json_filterend_user_id

    params["filter[one_time]"] = filterone_time

    json_fields: dict[str, Any] | Unset = UNSET
    if not isinstance(fields, Unset):
        json_fields = fields.to_dict()
    if not isinstance(json_fields, Unset):
        params.update(json_fields)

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
        "url": "/instruments",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | None:
    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: ListInstrumentsPage | Unset = UNSET,
    sort: ListInstrumentsSortType0 | Unset = "-created_at",
    filterid: UUID | Unset = UNSET,
    filterapp_key: str | Unset = UNSET,
    filterexternal_id: str | Unset = UNSET,
    filterend_user_id: UUID | Unset = UNSET,
    filterone_time: bool | Unset = UNSET,
    fields: ListInstrumentsFields | Unset = UNSET,
    include: list[ListInstrumentsIncludeItem] | Unset = UNSET,
) -> Response[Error]:
    """List Instruments

     Lists all Instruments

    Args:
        page (ListInstrumentsPage | Unset):
        sort (ListInstrumentsSortType0 | Unset):  Default: '-created_at'.
        filterid (UUID | Unset):
        filterapp_key (str | Unset):
        filterexternal_id (str | Unset):
        filterend_user_id (UUID | Unset):
        filterone_time (bool | Unset):
        fields (ListInstrumentsFields | Unset):
        include (list[ListInstrumentsIncludeItem] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error]
    """

    kwargs = _get_kwargs(
        page=page,
        sort=sort,
        filterid=filterid,
        filterapp_key=filterapp_key,
        filterexternal_id=filterexternal_id,
        filterend_user_id=filterend_user_id,
        filterone_time=filterone_time,
        fields=fields,
        include=include,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    page: ListInstrumentsPage | Unset = UNSET,
    sort: ListInstrumentsSortType0 | Unset = "-created_at",
    filterid: UUID | Unset = UNSET,
    filterapp_key: str | Unset = UNSET,
    filterexternal_id: str | Unset = UNSET,
    filterend_user_id: UUID | Unset = UNSET,
    filterone_time: bool | Unset = UNSET,
    fields: ListInstrumentsFields | Unset = UNSET,
    include: list[ListInstrumentsIncludeItem] | Unset = UNSET,
) -> Error | None:
    """List Instruments

     Lists all Instruments

    Args:
        page (ListInstrumentsPage | Unset):
        sort (ListInstrumentsSortType0 | Unset):  Default: '-created_at'.
        filterid (UUID | Unset):
        filterapp_key (str | Unset):
        filterexternal_id (str | Unset):
        filterend_user_id (UUID | Unset):
        filterone_time (bool | Unset):
        fields (ListInstrumentsFields | Unset):
        include (list[ListInstrumentsIncludeItem] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error
    """

    return sync_detailed(
        client=client,
        page=page,
        sort=sort,
        filterid=filterid,
        filterapp_key=filterapp_key,
        filterexternal_id=filterexternal_id,
        filterend_user_id=filterend_user_id,
        filterone_time=filterone_time,
        fields=fields,
        include=include,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: ListInstrumentsPage | Unset = UNSET,
    sort: ListInstrumentsSortType0 | Unset = "-created_at",
    filterid: UUID | Unset = UNSET,
    filterapp_key: str | Unset = UNSET,
    filterexternal_id: str | Unset = UNSET,
    filterend_user_id: UUID | Unset = UNSET,
    filterone_time: bool | Unset = UNSET,
    fields: ListInstrumentsFields | Unset = UNSET,
    include: list[ListInstrumentsIncludeItem] | Unset = UNSET,
) -> Response[Error]:
    """List Instruments

     Lists all Instruments

    Args:
        page (ListInstrumentsPage | Unset):
        sort (ListInstrumentsSortType0 | Unset):  Default: '-created_at'.
        filterid (UUID | Unset):
        filterapp_key (str | Unset):
        filterexternal_id (str | Unset):
        filterend_user_id (UUID | Unset):
        filterone_time (bool | Unset):
        fields (ListInstrumentsFields | Unset):
        include (list[ListInstrumentsIncludeItem] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error]
    """

    kwargs = _get_kwargs(
        page=page,
        sort=sort,
        filterid=filterid,
        filterapp_key=filterapp_key,
        filterexternal_id=filterexternal_id,
        filterend_user_id=filterend_user_id,
        filterone_time=filterone_time,
        fields=fields,
        include=include,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    page: ListInstrumentsPage | Unset = UNSET,
    sort: ListInstrumentsSortType0 | Unset = "-created_at",
    filterid: UUID | Unset = UNSET,
    filterapp_key: str | Unset = UNSET,
    filterexternal_id: str | Unset = UNSET,
    filterend_user_id: UUID | Unset = UNSET,
    filterone_time: bool | Unset = UNSET,
    fields: ListInstrumentsFields | Unset = UNSET,
    include: list[ListInstrumentsIncludeItem] | Unset = UNSET,
) -> Error | None:
    """List Instruments

     Lists all Instruments

    Args:
        page (ListInstrumentsPage | Unset):
        sort (ListInstrumentsSortType0 | Unset):  Default: '-created_at'.
        filterid (UUID | Unset):
        filterapp_key (str | Unset):
        filterexternal_id (str | Unset):
        filterend_user_id (UUID | Unset):
        filterone_time (bool | Unset):
        fields (ListInstrumentsFields | Unset):
        include (list[ListInstrumentsIncludeItem] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error
    """

    return (
        await asyncio_detailed(
            client=client,
            page=page,
            sort=sort,
            filterid=filterid,
            filterapp_key=filterapp_key,
            filterexternal_id=filterexternal_id,
            filterend_user_id=filterend_user_id,
            filterone_time=filterone_time,
            fields=fields,
            include=include,
        )
    ).parsed
