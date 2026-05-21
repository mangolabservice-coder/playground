from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.payment_intent import PaymentIntent
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PaymentIntent | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/payment-intents",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PaymentIntent | None:
    if response.status_code == 201:
        response_201 = PaymentIntent.from_dict(response.json())

        return response_201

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
) -> Response[Error | PaymentIntent]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PaymentIntent | Unset = UNSET,
) -> Response[Error | PaymentIntent]:
    """Create a Payment Intent

     Creates a new Payment Intent. A Payment Intent guides you through the process of collecting a
    payment from your customer.

    By default the payment is captured automatically when the customer completes the payment. To
    authorize first and capture later, set `manual_capture` to `true` in the request body; after the
    client confirms the payment (e.g. with Stripe.js using the returned `client_secret`), call POST
    `/payment-intents/{id}/capture` to capture the full amount.

    Args:
        body (PaymentIntent | Unset): This is the request/response body when creating a Payment
            Intent

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaymentIntent]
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
    body: PaymentIntent | Unset = UNSET,
) -> Error | PaymentIntent | None:
    """Create a Payment Intent

     Creates a new Payment Intent. A Payment Intent guides you through the process of collecting a
    payment from your customer.

    By default the payment is captured automatically when the customer completes the payment. To
    authorize first and capture later, set `manual_capture` to `true` in the request body; after the
    client confirms the payment (e.g. with Stripe.js using the returned `client_secret`), call POST
    `/payment-intents/{id}/capture` to capture the full amount.

    Args:
        body (PaymentIntent | Unset): This is the request/response body when creating a Payment
            Intent

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaymentIntent
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PaymentIntent | Unset = UNSET,
) -> Response[Error | PaymentIntent]:
    """Create a Payment Intent

     Creates a new Payment Intent. A Payment Intent guides you through the process of collecting a
    payment from your customer.

    By default the payment is captured automatically when the customer completes the payment. To
    authorize first and capture later, set `manual_capture` to `true` in the request body; after the
    client confirms the payment (e.g. with Stripe.js using the returned `client_secret`), call POST
    `/payment-intents/{id}/capture` to capture the full amount.

    Args:
        body (PaymentIntent | Unset): This is the request/response body when creating a Payment
            Intent

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaymentIntent]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: PaymentIntent | Unset = UNSET,
) -> Error | PaymentIntent | None:
    """Create a Payment Intent

     Creates a new Payment Intent. A Payment Intent guides you through the process of collecting a
    payment from your customer.

    By default the payment is captured automatically when the customer completes the payment. To
    authorize first and capture later, set `manual_capture` to `true` in the request body; after the
    client confirms the payment (e.g. with Stripe.js using the returned `client_secret`), call POST
    `/payment-intents/{id}/capture` to capture the full amount.

    Args:
        body (PaymentIntent | Unset): This is the request/response body when creating a Payment
            Intent

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaymentIntent
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
