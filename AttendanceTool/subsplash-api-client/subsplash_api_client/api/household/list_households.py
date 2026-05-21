import datetime
from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_households_fields import ListHouseholdsFields
from ...models.list_households_filterstatus import ListHouseholdsFilterstatus
from ...models.list_households_page import ListHouseholdsPage
from ...models.list_households_response_200 import ListHouseholdsResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    page: ListHouseholdsPage | Unset = UNSET,
    fields: ListHouseholdsFields | Unset = UNSET,
    filterid: UUID | Unset = UNSET,
    filterstatus: ListHouseholdsFilterstatus | Unset = "active",
    filterexternal_id: str | Unset = UNSET,
    filtercreated_at: datetime.datetime | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_page: dict[str, Any] | Unset = UNSET
    if not isinstance(page, Unset):
        json_page = page.to_dict()
    if not isinstance(json_page, Unset):
        params.update(json_page)

    json_fields: dict[str, Any] | Unset = UNSET
    if not isinstance(fields, Unset):
        json_fields = fields.to_dict()
    if not isinstance(json_fields, Unset):
        params.update(json_fields)

    json_filterid: str | Unset = UNSET
    if not isinstance(filterid, Unset):
        json_filterid = str(filterid)
    params["filter[id]"] = json_filterid

    json_filterstatus: str | Unset = UNSET
    if not isinstance(filterstatus, Unset):
        json_filterstatus = filterstatus

    params["filter[status]"] = json_filterstatus

    params["filter[external_id]"] = filterexternal_id

    json_filtercreated_at: str | Unset = UNSET
    if not isinstance(filtercreated_at, Unset):
        json_filtercreated_at = filtercreated_at.isoformat()
    params["filter[created_at]"] = json_filtercreated_at

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/people/v1/households",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ListHouseholdsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListHouseholdsResponse200.from_dict(response.json())

        return response_200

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | ListHouseholdsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: ListHouseholdsPage | Unset = UNSET,
    fields: ListHouseholdsFields | Unset = UNSET,
    filterid: UUID | Unset = UNSET,
    filterstatus: ListHouseholdsFilterstatus | Unset = "active",
    filterexternal_id: str | Unset = UNSET,
    filtercreated_at: datetime.datetime | Unset = UNSET,
) -> Response[Error | ListHouseholdsResponse200]:
    """List Households

    Args:
        page (ListHouseholdsPage | Unset):
        fields (ListHouseholdsFields | Unset):
        filterid (UUID | Unset):
        filterstatus (ListHouseholdsFilterstatus | Unset):  Default: 'active'.
        filterexternal_id (str | Unset):
        filtercreated_at (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListHouseholdsResponse200]
    """

    kwargs = _get_kwargs(
        page=page,
        fields=fields,
        filterid=filterid,
        filterstatus=filterstatus,
        filterexternal_id=filterexternal_id,
        filtercreated_at=filtercreated_at,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    page: ListHouseholdsPage | Unset = UNSET,
    fields: ListHouseholdsFields | Unset = UNSET,
    filterid: UUID | Unset = UNSET,
    filterstatus: ListHouseholdsFilterstatus | Unset = "active",
    filterexternal_id: str | Unset = UNSET,
    filtercreated_at: datetime.datetime | Unset = UNSET,
) -> Error | ListHouseholdsResponse200 | None:
    """List Households

    Args:
        page (ListHouseholdsPage | Unset):
        fields (ListHouseholdsFields | Unset):
        filterid (UUID | Unset):
        filterstatus (ListHouseholdsFilterstatus | Unset):  Default: 'active'.
        filterexternal_id (str | Unset):
        filtercreated_at (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListHouseholdsResponse200
    """

    return sync_detailed(
        client=client,
        page=page,
        fields=fields,
        filterid=filterid,
        filterstatus=filterstatus,
        filterexternal_id=filterexternal_id,
        filtercreated_at=filtercreated_at,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: ListHouseholdsPage | Unset = UNSET,
    fields: ListHouseholdsFields | Unset = UNSET,
    filterid: UUID | Unset = UNSET,
    filterstatus: ListHouseholdsFilterstatus | Unset = "active",
    filterexternal_id: str | Unset = UNSET,
    filtercreated_at: datetime.datetime | Unset = UNSET,
) -> Response[Error | ListHouseholdsResponse200]:
    """List Households

    Args:
        page (ListHouseholdsPage | Unset):
        fields (ListHouseholdsFields | Unset):
        filterid (UUID | Unset):
        filterstatus (ListHouseholdsFilterstatus | Unset):  Default: 'active'.
        filterexternal_id (str | Unset):
        filtercreated_at (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListHouseholdsResponse200]
    """

    kwargs = _get_kwargs(
        page=page,
        fields=fields,
        filterid=filterid,
        filterstatus=filterstatus,
        filterexternal_id=filterexternal_id,
        filtercreated_at=filtercreated_at,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    page: ListHouseholdsPage | Unset = UNSET,
    fields: ListHouseholdsFields | Unset = UNSET,
    filterid: UUID | Unset = UNSET,
    filterstatus: ListHouseholdsFilterstatus | Unset = "active",
    filterexternal_id: str | Unset = UNSET,
    filtercreated_at: datetime.datetime | Unset = UNSET,
) -> Error | ListHouseholdsResponse200 | None:
    """List Households

    Args:
        page (ListHouseholdsPage | Unset):
        fields (ListHouseholdsFields | Unset):
        filterid (UUID | Unset):
        filterstatus (ListHouseholdsFilterstatus | Unset):  Default: 'active'.
        filterexternal_id (str | Unset):
        filtercreated_at (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListHouseholdsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            page=page,
            fields=fields,
            filterid=filterid,
            filterstatus=filterstatus,
            filterexternal_id=filterexternal_id,
            filtercreated_at=filtercreated_at,
        )
    ).parsed
