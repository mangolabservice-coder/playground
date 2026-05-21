import datetime
from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_profiles_fields import ListProfilesFields
from ...models.list_profiles_filterstatus import ListProfilesFilterstatus
from ...models.list_profiles_page import ListProfilesPage
from ...models.list_profiles_response_200 import ListProfilesResponse200
from ...models.list_profiles_sort_type_0 import ListProfilesSortType0
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    page: ListProfilesPage | Unset = UNSET,
    sort: ListProfilesSortType0 | Unset = "-created_at",
    fields: ListProfilesFields | Unset = UNSET,
    filterid: UUID | Unset = UNSET,
    filteremail: str | Unset = UNSET,
    filteremails: str | Unset = UNSET,
    filterfirst_name: str | Unset = UNSET,
    filterlast_name: str | Unset = UNSET,
    filterdob_day: int | Unset = UNSET,
    filterdob_month: int | Unset = UNSET,
    filterdate_of_birth: datetime.date | Unset = UNSET,
    filtergraduation_year: int | Unset = UNSET,
    filtergender: str | Unset = UNSET,
    filterexternal_id: str | Unset = UNSET,
    filtershort_id: int | Unset = UNSET,
    filteraddress_id: UUID | Unset = UNSET,
    filterphone: str | Unset = UNSET,
    filterphones: str | Unset = UNSET,
    filtercreated_at: datetime.datetime | Unset = UNSET,
    filterupdated_at: datetime.datetime | Unset = UNSET,
    filterstatus: ListProfilesFilterstatus | Unset = "active",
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

    json_fields: dict[str, Any] | Unset = UNSET
    if not isinstance(fields, Unset):
        json_fields = fields.to_dict()
    if not isinstance(json_fields, Unset):
        params.update(json_fields)

    json_filterid: str | Unset = UNSET
    if not isinstance(filterid, Unset):
        json_filterid = str(filterid)
    params["filter[id]"] = json_filterid

    params["filter[email]"] = filteremail

    params["filter[emails]"] = filteremails

    params["filter[first_name]"] = filterfirst_name

    params["filter[last_name]"] = filterlast_name

    params["filter[dob_day]"] = filterdob_day

    params["filter[dob_month]"] = filterdob_month

    json_filterdate_of_birth: str | Unset = UNSET
    if not isinstance(filterdate_of_birth, Unset):
        json_filterdate_of_birth = filterdate_of_birth.isoformat()
    params["filter[date_of_birth]"] = json_filterdate_of_birth

    params["filter[graduation_year]"] = filtergraduation_year

    params["filter[gender]"] = filtergender

    params["filter[external_id]"] = filterexternal_id

    params["filter[short_id]"] = filtershort_id

    json_filteraddress_id: str | Unset = UNSET
    if not isinstance(filteraddress_id, Unset):
        json_filteraddress_id = str(filteraddress_id)
    params["filter[address.id]"] = json_filteraddress_id

    params["filter[phone]"] = filterphone

    params["filter[phones]"] = filterphones

    json_filtercreated_at: str | Unset = UNSET
    if not isinstance(filtercreated_at, Unset):
        json_filtercreated_at = filtercreated_at.isoformat()
    params["filter[created_at]"] = json_filtercreated_at

    json_filterupdated_at: str | Unset = UNSET
    if not isinstance(filterupdated_at, Unset):
        json_filterupdated_at = filterupdated_at.isoformat()
    params["filter[updated_at]"] = json_filterupdated_at

    json_filterstatus: str | Unset = UNSET
    if not isinstance(filterstatus, Unset):
        json_filterstatus = filterstatus

    params["filter[status]"] = json_filterstatus

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/people/v1/profiles",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ListProfilesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListProfilesResponse200.from_dict(response.json())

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
) -> Response[Error | ListProfilesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: ListProfilesPage | Unset = UNSET,
    sort: ListProfilesSortType0 | Unset = "-created_at",
    fields: ListProfilesFields | Unset = UNSET,
    filterid: UUID | Unset = UNSET,
    filteremail: str | Unset = UNSET,
    filteremails: str | Unset = UNSET,
    filterfirst_name: str | Unset = UNSET,
    filterlast_name: str | Unset = UNSET,
    filterdob_day: int | Unset = UNSET,
    filterdob_month: int | Unset = UNSET,
    filterdate_of_birth: datetime.date | Unset = UNSET,
    filtergraduation_year: int | Unset = UNSET,
    filtergender: str | Unset = UNSET,
    filterexternal_id: str | Unset = UNSET,
    filtershort_id: int | Unset = UNSET,
    filteraddress_id: UUID | Unset = UNSET,
    filterphone: str | Unset = UNSET,
    filterphones: str | Unset = UNSET,
    filtercreated_at: datetime.datetime | Unset = UNSET,
    filterupdated_at: datetime.datetime | Unset = UNSET,
    filterstatus: ListProfilesFilterstatus | Unset = "active",
) -> Response[Error | ListProfilesResponse200]:
    """List Profiles

    Args:
        page (ListProfilesPage | Unset):
        sort (ListProfilesSortType0 | Unset):  Default: '-created_at'.
        fields (ListProfilesFields | Unset):
        filterid (UUID | Unset):
        filteremail (str | Unset):
        filteremails (str | Unset):
        filterfirst_name (str | Unset):
        filterlast_name (str | Unset):
        filterdob_day (int | Unset):
        filterdob_month (int | Unset):
        filterdate_of_birth (datetime.date | Unset):  Example: 1981-05-23.
        filtergraduation_year (int | Unset):
        filtergender (str | Unset):  Example: male.
        filterexternal_id (str | Unset):
        filtershort_id (int | Unset):
        filteraddress_id (UUID | Unset):  Example: 21785cf5-944f-4f1b-a97a-a9b8dff1d91a.
        filterphone (str | Unset): An unformatted phone number. Follows the
            [E.164](https://www.itu.int/rec/T-REC-E.164/en) standard which allows for up to 15 digits
            for a complete international phone number. Example: 2538081983.
        filterphones (str | Unset): An unformatted phone number. Follows the
            [E.164](https://www.itu.int/rec/T-REC-E.164/en) standard which allows for up to 15 digits
            for a complete international phone number. Example: 2538081983.
        filtercreated_at (datetime.datetime | Unset):
        filterupdated_at (datetime.datetime | Unset):
        filterstatus (ListProfilesFilterstatus | Unset):  Default: 'active'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListProfilesResponse200]
    """

    kwargs = _get_kwargs(
        page=page,
        sort=sort,
        fields=fields,
        filterid=filterid,
        filteremail=filteremail,
        filteremails=filteremails,
        filterfirst_name=filterfirst_name,
        filterlast_name=filterlast_name,
        filterdob_day=filterdob_day,
        filterdob_month=filterdob_month,
        filterdate_of_birth=filterdate_of_birth,
        filtergraduation_year=filtergraduation_year,
        filtergender=filtergender,
        filterexternal_id=filterexternal_id,
        filtershort_id=filtershort_id,
        filteraddress_id=filteraddress_id,
        filterphone=filterphone,
        filterphones=filterphones,
        filtercreated_at=filtercreated_at,
        filterupdated_at=filterupdated_at,
        filterstatus=filterstatus,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    page: ListProfilesPage | Unset = UNSET,
    sort: ListProfilesSortType0 | Unset = "-created_at",
    fields: ListProfilesFields | Unset = UNSET,
    filterid: UUID | Unset = UNSET,
    filteremail: str | Unset = UNSET,
    filteremails: str | Unset = UNSET,
    filterfirst_name: str | Unset = UNSET,
    filterlast_name: str | Unset = UNSET,
    filterdob_day: int | Unset = UNSET,
    filterdob_month: int | Unset = UNSET,
    filterdate_of_birth: datetime.date | Unset = UNSET,
    filtergraduation_year: int | Unset = UNSET,
    filtergender: str | Unset = UNSET,
    filterexternal_id: str | Unset = UNSET,
    filtershort_id: int | Unset = UNSET,
    filteraddress_id: UUID | Unset = UNSET,
    filterphone: str | Unset = UNSET,
    filterphones: str | Unset = UNSET,
    filtercreated_at: datetime.datetime | Unset = UNSET,
    filterupdated_at: datetime.datetime | Unset = UNSET,
    filterstatus: ListProfilesFilterstatus | Unset = "active",
) -> Error | ListProfilesResponse200 | None:
    """List Profiles

    Args:
        page (ListProfilesPage | Unset):
        sort (ListProfilesSortType0 | Unset):  Default: '-created_at'.
        fields (ListProfilesFields | Unset):
        filterid (UUID | Unset):
        filteremail (str | Unset):
        filteremails (str | Unset):
        filterfirst_name (str | Unset):
        filterlast_name (str | Unset):
        filterdob_day (int | Unset):
        filterdob_month (int | Unset):
        filterdate_of_birth (datetime.date | Unset):  Example: 1981-05-23.
        filtergraduation_year (int | Unset):
        filtergender (str | Unset):  Example: male.
        filterexternal_id (str | Unset):
        filtershort_id (int | Unset):
        filteraddress_id (UUID | Unset):  Example: 21785cf5-944f-4f1b-a97a-a9b8dff1d91a.
        filterphone (str | Unset): An unformatted phone number. Follows the
            [E.164](https://www.itu.int/rec/T-REC-E.164/en) standard which allows for up to 15 digits
            for a complete international phone number. Example: 2538081983.
        filterphones (str | Unset): An unformatted phone number. Follows the
            [E.164](https://www.itu.int/rec/T-REC-E.164/en) standard which allows for up to 15 digits
            for a complete international phone number. Example: 2538081983.
        filtercreated_at (datetime.datetime | Unset):
        filterupdated_at (datetime.datetime | Unset):
        filterstatus (ListProfilesFilterstatus | Unset):  Default: 'active'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListProfilesResponse200
    """

    return sync_detailed(
        client=client,
        page=page,
        sort=sort,
        fields=fields,
        filterid=filterid,
        filteremail=filteremail,
        filteremails=filteremails,
        filterfirst_name=filterfirst_name,
        filterlast_name=filterlast_name,
        filterdob_day=filterdob_day,
        filterdob_month=filterdob_month,
        filterdate_of_birth=filterdate_of_birth,
        filtergraduation_year=filtergraduation_year,
        filtergender=filtergender,
        filterexternal_id=filterexternal_id,
        filtershort_id=filtershort_id,
        filteraddress_id=filteraddress_id,
        filterphone=filterphone,
        filterphones=filterphones,
        filtercreated_at=filtercreated_at,
        filterupdated_at=filterupdated_at,
        filterstatus=filterstatus,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: ListProfilesPage | Unset = UNSET,
    sort: ListProfilesSortType0 | Unset = "-created_at",
    fields: ListProfilesFields | Unset = UNSET,
    filterid: UUID | Unset = UNSET,
    filteremail: str | Unset = UNSET,
    filteremails: str | Unset = UNSET,
    filterfirst_name: str | Unset = UNSET,
    filterlast_name: str | Unset = UNSET,
    filterdob_day: int | Unset = UNSET,
    filterdob_month: int | Unset = UNSET,
    filterdate_of_birth: datetime.date | Unset = UNSET,
    filtergraduation_year: int | Unset = UNSET,
    filtergender: str | Unset = UNSET,
    filterexternal_id: str | Unset = UNSET,
    filtershort_id: int | Unset = UNSET,
    filteraddress_id: UUID | Unset = UNSET,
    filterphone: str | Unset = UNSET,
    filterphones: str | Unset = UNSET,
    filtercreated_at: datetime.datetime | Unset = UNSET,
    filterupdated_at: datetime.datetime | Unset = UNSET,
    filterstatus: ListProfilesFilterstatus | Unset = "active",
) -> Response[Error | ListProfilesResponse200]:
    """List Profiles

    Args:
        page (ListProfilesPage | Unset):
        sort (ListProfilesSortType0 | Unset):  Default: '-created_at'.
        fields (ListProfilesFields | Unset):
        filterid (UUID | Unset):
        filteremail (str | Unset):
        filteremails (str | Unset):
        filterfirst_name (str | Unset):
        filterlast_name (str | Unset):
        filterdob_day (int | Unset):
        filterdob_month (int | Unset):
        filterdate_of_birth (datetime.date | Unset):  Example: 1981-05-23.
        filtergraduation_year (int | Unset):
        filtergender (str | Unset):  Example: male.
        filterexternal_id (str | Unset):
        filtershort_id (int | Unset):
        filteraddress_id (UUID | Unset):  Example: 21785cf5-944f-4f1b-a97a-a9b8dff1d91a.
        filterphone (str | Unset): An unformatted phone number. Follows the
            [E.164](https://www.itu.int/rec/T-REC-E.164/en) standard which allows for up to 15 digits
            for a complete international phone number. Example: 2538081983.
        filterphones (str | Unset): An unformatted phone number. Follows the
            [E.164](https://www.itu.int/rec/T-REC-E.164/en) standard which allows for up to 15 digits
            for a complete international phone number. Example: 2538081983.
        filtercreated_at (datetime.datetime | Unset):
        filterupdated_at (datetime.datetime | Unset):
        filterstatus (ListProfilesFilterstatus | Unset):  Default: 'active'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListProfilesResponse200]
    """

    kwargs = _get_kwargs(
        page=page,
        sort=sort,
        fields=fields,
        filterid=filterid,
        filteremail=filteremail,
        filteremails=filteremails,
        filterfirst_name=filterfirst_name,
        filterlast_name=filterlast_name,
        filterdob_day=filterdob_day,
        filterdob_month=filterdob_month,
        filterdate_of_birth=filterdate_of_birth,
        filtergraduation_year=filtergraduation_year,
        filtergender=filtergender,
        filterexternal_id=filterexternal_id,
        filtershort_id=filtershort_id,
        filteraddress_id=filteraddress_id,
        filterphone=filterphone,
        filterphones=filterphones,
        filtercreated_at=filtercreated_at,
        filterupdated_at=filterupdated_at,
        filterstatus=filterstatus,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    page: ListProfilesPage | Unset = UNSET,
    sort: ListProfilesSortType0 | Unset = "-created_at",
    fields: ListProfilesFields | Unset = UNSET,
    filterid: UUID | Unset = UNSET,
    filteremail: str | Unset = UNSET,
    filteremails: str | Unset = UNSET,
    filterfirst_name: str | Unset = UNSET,
    filterlast_name: str | Unset = UNSET,
    filterdob_day: int | Unset = UNSET,
    filterdob_month: int | Unset = UNSET,
    filterdate_of_birth: datetime.date | Unset = UNSET,
    filtergraduation_year: int | Unset = UNSET,
    filtergender: str | Unset = UNSET,
    filterexternal_id: str | Unset = UNSET,
    filtershort_id: int | Unset = UNSET,
    filteraddress_id: UUID | Unset = UNSET,
    filterphone: str | Unset = UNSET,
    filterphones: str | Unset = UNSET,
    filtercreated_at: datetime.datetime | Unset = UNSET,
    filterupdated_at: datetime.datetime | Unset = UNSET,
    filterstatus: ListProfilesFilterstatus | Unset = "active",
) -> Error | ListProfilesResponse200 | None:
    """List Profiles

    Args:
        page (ListProfilesPage | Unset):
        sort (ListProfilesSortType0 | Unset):  Default: '-created_at'.
        fields (ListProfilesFields | Unset):
        filterid (UUID | Unset):
        filteremail (str | Unset):
        filteremails (str | Unset):
        filterfirst_name (str | Unset):
        filterlast_name (str | Unset):
        filterdob_day (int | Unset):
        filterdob_month (int | Unset):
        filterdate_of_birth (datetime.date | Unset):  Example: 1981-05-23.
        filtergraduation_year (int | Unset):
        filtergender (str | Unset):  Example: male.
        filterexternal_id (str | Unset):
        filtershort_id (int | Unset):
        filteraddress_id (UUID | Unset):  Example: 21785cf5-944f-4f1b-a97a-a9b8dff1d91a.
        filterphone (str | Unset): An unformatted phone number. Follows the
            [E.164](https://www.itu.int/rec/T-REC-E.164/en) standard which allows for up to 15 digits
            for a complete international phone number. Example: 2538081983.
        filterphones (str | Unset): An unformatted phone number. Follows the
            [E.164](https://www.itu.int/rec/T-REC-E.164/en) standard which allows for up to 15 digits
            for a complete international phone number. Example: 2538081983.
        filtercreated_at (datetime.datetime | Unset):
        filterupdated_at (datetime.datetime | Unset):
        filterstatus (ListProfilesFilterstatus | Unset):  Default: 'active'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListProfilesResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            page=page,
            sort=sort,
            fields=fields,
            filterid=filterid,
            filteremail=filteremail,
            filteremails=filteremails,
            filterfirst_name=filterfirst_name,
            filterlast_name=filterlast_name,
            filterdob_day=filterdob_day,
            filterdob_month=filterdob_month,
            filterdate_of_birth=filterdate_of_birth,
            filtergraduation_year=filtergraduation_year,
            filtergender=filtergender,
            filterexternal_id=filterexternal_id,
            filtershort_id=filtershort_id,
            filteraddress_id=filteraddress_id,
            filterphone=filterphone,
            filterphones=filterphones,
            filtercreated_at=filtercreated_at,
            filterupdated_at=filterupdated_at,
            filterstatus=filterstatus,
        )
    ).parsed
