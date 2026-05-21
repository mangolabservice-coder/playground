from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.rotate_webhook_secret_body import RotateWebhookSecretBody
from ...models.rotate_webhook_secret_response_200 import RotateWebhookSecretResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: str,
    *,
    body: RotateWebhookSecretBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/webhooks/v1/webhooks/{id}/rotate-secret".format(
            id=quote(str(id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | RotateWebhookSecretResponse200 | None:
    if response.status_code == 200:
        response_200 = RotateWebhookSecretResponse200.from_dict(response.json())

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | RotateWebhookSecretResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RotateWebhookSecretBody | Unset = UNSET,
) -> Response[Error | RotateWebhookSecretResponse200]:
    r"""Rotate a Webhook's Secret

     Rotates a webhook's secret. The secret may be rotated immediately
    (when=\"now\") or after a 24 hour delay (when=\"delayed\").

    Rotating a secret immediately will cause webhook requests to be signed
    with the new secret, so webhook verification will fail until the local
    secret has been updated.

    Rotating a secret after a delay will not have any immediate effect.
    Webhook requests will continue to be signed with the existing secret for
    24 hours. After this time has elapsed they will be signed with the new
    secret.

    Args:
        id (str):
        body (RotateWebhookSecretBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RotateWebhookSecretResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RotateWebhookSecretBody | Unset = UNSET,
) -> Error | RotateWebhookSecretResponse200 | None:
    r"""Rotate a Webhook's Secret

     Rotates a webhook's secret. The secret may be rotated immediately
    (when=\"now\") or after a 24 hour delay (when=\"delayed\").

    Rotating a secret immediately will cause webhook requests to be signed
    with the new secret, so webhook verification will fail until the local
    secret has been updated.

    Rotating a secret after a delay will not have any immediate effect.
    Webhook requests will continue to be signed with the existing secret for
    24 hours. After this time has elapsed they will be signed with the new
    secret.

    Args:
        id (str):
        body (RotateWebhookSecretBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RotateWebhookSecretResponse200
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RotateWebhookSecretBody | Unset = UNSET,
) -> Response[Error | RotateWebhookSecretResponse200]:
    r"""Rotate a Webhook's Secret

     Rotates a webhook's secret. The secret may be rotated immediately
    (when=\"now\") or after a 24 hour delay (when=\"delayed\").

    Rotating a secret immediately will cause webhook requests to be signed
    with the new secret, so webhook verification will fail until the local
    secret has been updated.

    Rotating a secret after a delay will not have any immediate effect.
    Webhook requests will continue to be signed with the existing secret for
    24 hours. After this time has elapsed they will be signed with the new
    secret.

    Args:
        id (str):
        body (RotateWebhookSecretBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RotateWebhookSecretResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RotateWebhookSecretBody | Unset = UNSET,
) -> Error | RotateWebhookSecretResponse200 | None:
    r"""Rotate a Webhook's Secret

     Rotates a webhook's secret. The secret may be rotated immediately
    (when=\"now\") or after a 24 hour delay (when=\"delayed\").

    Rotating a secret immediately will cause webhook requests to be signed
    with the new secret, so webhook verification will fail until the local
    secret has been updated.

    Rotating a secret after a delay will not have any immediate effect.
    Webhook requests will continue to be signed with the existing secret for
    24 hours. After this time has elapsed they will be signed with the new
    secret.

    Args:
        id (str):
        body (RotateWebhookSecretBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RotateWebhookSecretResponse200
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
