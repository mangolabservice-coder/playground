from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/people/v1/households/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | Error | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error]:
    """Delete a Household

     This endpoint deletes a household resource and removes all of it's members, trusted people and
    guests from the household.

    Notes:
      * A specific member can be removed by [PATCHing the household](https://api-
    docs.subsplash.net/people/#tag/Household/operation/UpdateHousehold) or by [PATCHing the
    profile](https://api-docs.subsplash.net/people/#tag/Profile/operation/UpdateProfile) and setting the
    household to `null`.
      * A specific trusted person or guest can be removed by [DELETING the household
    relationship](https://api-
    docs.subsplash.net/people/#tag/HouseholdRelationship/operation/DeleteHouseholdRelationship).

    Args:
        id (UUID): The unique identifier for the resource. Example:
            21785cf5-944f-4f1b-a97a-a9b8dff1d91a.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """Delete a Household

     This endpoint deletes a household resource and removes all of it's members, trusted people and
    guests from the household.

    Notes:
      * A specific member can be removed by [PATCHing the household](https://api-
    docs.subsplash.net/people/#tag/Household/operation/UpdateHousehold) or by [PATCHing the
    profile](https://api-docs.subsplash.net/people/#tag/Profile/operation/UpdateProfile) and setting the
    household to `null`.
      * A specific trusted person or guest can be removed by [DELETING the household
    relationship](https://api-
    docs.subsplash.net/people/#tag/HouseholdRelationship/operation/DeleteHouseholdRelationship).

    Args:
        id (UUID): The unique identifier for the resource. Example:
            21785cf5-944f-4f1b-a97a-a9b8dff1d91a.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error]:
    """Delete a Household

     This endpoint deletes a household resource and removes all of it's members, trusted people and
    guests from the household.

    Notes:
      * A specific member can be removed by [PATCHing the household](https://api-
    docs.subsplash.net/people/#tag/Household/operation/UpdateHousehold) or by [PATCHing the
    profile](https://api-docs.subsplash.net/people/#tag/Profile/operation/UpdateProfile) and setting the
    household to `null`.
      * A specific trusted person or guest can be removed by [DELETING the household
    relationship](https://api-
    docs.subsplash.net/people/#tag/HouseholdRelationship/operation/DeleteHouseholdRelationship).

    Args:
        id (UUID): The unique identifier for the resource. Example:
            21785cf5-944f-4f1b-a97a-a9b8dff1d91a.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """Delete a Household

     This endpoint deletes a household resource and removes all of it's members, trusted people and
    guests from the household.

    Notes:
      * A specific member can be removed by [PATCHing the household](https://api-
    docs.subsplash.net/people/#tag/Household/operation/UpdateHousehold) or by [PATCHing the
    profile](https://api-docs.subsplash.net/people/#tag/Profile/operation/UpdateProfile) and setting the
    household to `null`.
      * A specific trusted person or guest can be removed by [DELETING the household
    relationship](https://api-
    docs.subsplash.net/people/#tag/HouseholdRelationship/operation/DeleteHouseholdRelationship).

    Args:
        id (UUID): The unique identifier for the resource. Example:
            21785cf5-944f-4f1b-a97a-a9b8dff1d91a.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
