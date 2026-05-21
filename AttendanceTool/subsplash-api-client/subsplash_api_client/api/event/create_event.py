from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.event import Event
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: Event | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/events/v2/events",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ErrorResponse | Event | None:
    if response.status_code == 201:
        response_201 = Event.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | Event]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: Event | Unset = UNSET,
) -> Response[ErrorResponse | Event]:
    """Create an Event

     Adds a new Event. If the new event is part of a calendar with images and
    the provided event does not include any images, the calendar's images
    will be applied to the event.

    If RepeatingEvent embedded on Event, next instance in repeating series will
    be created. All fields will be populated by RepeatingEvent values and any
    Event values included in request will be ignored, except the start_at value.
    If a specific start_at value provided with RepeatingEvent embed, Event instance
    will be created if instance does not already exist.

    app_key required

    Args:
        body (Event | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | Event]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: Event | Unset = UNSET,
) -> ErrorResponse | Event | None:
    """Create an Event

     Adds a new Event. If the new event is part of a calendar with images and
    the provided event does not include any images, the calendar's images
    will be applied to the event.

    If RepeatingEvent embedded on Event, next instance in repeating series will
    be created. All fields will be populated by RepeatingEvent values and any
    Event values included in request will be ignored, except the start_at value.
    If a specific start_at value provided with RepeatingEvent embed, Event instance
    will be created if instance does not already exist.

    app_key required

    Args:
        body (Event | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | Event
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: Event | Unset = UNSET,
) -> Response[ErrorResponse | Event]:
    """Create an Event

     Adds a new Event. If the new event is part of a calendar with images and
    the provided event does not include any images, the calendar's images
    will be applied to the event.

    If RepeatingEvent embedded on Event, next instance in repeating series will
    be created. All fields will be populated by RepeatingEvent values and any
    Event values included in request will be ignored, except the start_at value.
    If a specific start_at value provided with RepeatingEvent embed, Event instance
    will be created if instance does not already exist.

    app_key required

    Args:
        body (Event | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | Event]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: Event | Unset = UNSET,
) -> ErrorResponse | Event | None:
    """Create an Event

     Adds a new Event. If the new event is part of a calendar with images and
    the provided event does not include any images, the calendar's images
    will be applied to the event.

    If RepeatingEvent embedded on Event, next instance in repeating series will
    be created. All fields will be populated by RepeatingEvent values and any
    Event values included in request will be ignored, except the start_at value.
    If a specific start_at value provided with RepeatingEvent embed, Event instance
    will be created if instance does not already exist.

    app_key required

    Args:
        body (Event | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | Event
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
