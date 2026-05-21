import datetime
from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_payments_accept import ListPaymentsAccept
from ...models.list_payments_fields import ListPaymentsFields
from ...models.list_payments_fieldspayment import ListPaymentsFieldspayment
from ...models.list_payments_filterinstrument_type import (
    ListPaymentsFilterinstrumentType,
)
from ...models.list_payments_filterstatus import ListPaymentsFilterstatus
from ...models.list_payments_filtertype import ListPaymentsFiltertype
from ...models.list_payments_include import ListPaymentsInclude
from ...models.list_payments_page import ListPaymentsPage
from ...models.list_payments_response_200 import ListPaymentsResponse200
from ...models.list_payments_sort_type_0 import ListPaymentsSortType0
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    page: ListPaymentsPage | Unset = UNSET,
    sort: ListPaymentsSortType0 | Unset = "-created_at",
    filterid: UUID | Unset = UNSET,
    filterorg_key: str | Unset = UNSET,
    fields: ListPaymentsFields | Unset = UNSET,
    filterend_user_id: UUID | Unset = UNSET,
    filterform_response_id: UUID | Unset = UNSET,
    filtersubmission_id: UUID | Unset = UNSET,
    filterpayment_intent_id: str | Unset = UNSET,
    filterdonation_id: UUID | Unset = UNSET,
    filterremote_deposit_item_id: UUID | Unset = UNSET,
    filtercheckout_id: UUID | Unset = UNSET,
    include: ListPaymentsInclude | Unset = UNSET,
    filterpayout_id: UUID | Unset = UNSET,
    filteraccount_id: UUID | Unset = UNSET,
    filterauth_date: datetime.datetime | Unset = UNSET,
    filterauth_date_min: datetime.datetime | Unset = UNSET,
    filterauth_date_max: datetime.datetime | Unset = UNSET,
    filteramount_min: int | Unset = UNSET,
    filteramount_max: int | Unset = UNSET,
    filterstatus: ListPaymentsFilterstatus | Unset = UNSET,
    filtertype: ListPaymentsFiltertype | Unset = UNSET,
    filtersearch: str | Unset = UNSET,
    filterinstrument_type: ListPaymentsFilterinstrumentType | Unset = UNSET,
    filterform_id: UUID | Unset = UNSET,
    filterexternal_id: str | Unset = UNSET,
    fieldspayment: ListPaymentsFieldspayment | Unset = UNSET,
    accept: ListPaymentsAccept | Unset = "application/hal+json",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(accept, Unset):
        headers["Accept"] = str(accept)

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

    params["filter[org_key]"] = filterorg_key

    json_fields: dict[str, Any] | Unset = UNSET
    if not isinstance(fields, Unset):
        json_fields = fields.to_dict()
    if not isinstance(json_fields, Unset):
        params.update(json_fields)

    json_filterend_user_id: str | Unset = UNSET
    if not isinstance(filterend_user_id, Unset):
        json_filterend_user_id = str(filterend_user_id)
    params["filter[end-user.id]"] = json_filterend_user_id

    json_filterform_response_id: str | Unset = UNSET
    if not isinstance(filterform_response_id, Unset):
        json_filterform_response_id = str(filterform_response_id)
    params["filter[form-response.id]"] = json_filterform_response_id

    json_filtersubmission_id: str | Unset = UNSET
    if not isinstance(filtersubmission_id, Unset):
        json_filtersubmission_id = str(filtersubmission_id)
    params["filter[submission.id]"] = json_filtersubmission_id

    params["filter[payment-intent.id]"] = filterpayment_intent_id

    json_filterdonation_id: str | Unset = UNSET
    if not isinstance(filterdonation_id, Unset):
        json_filterdonation_id = str(filterdonation_id)
    params["filter[donation.id]"] = json_filterdonation_id

    json_filterremote_deposit_item_id: str | Unset = UNSET
    if not isinstance(filterremote_deposit_item_id, Unset):
        json_filterremote_deposit_item_id = str(filterremote_deposit_item_id)
    params["filter[remote-deposit-item.id]"] = json_filterremote_deposit_item_id

    json_filtercheckout_id: str | Unset = UNSET
    if not isinstance(filtercheckout_id, Unset):
        json_filtercheckout_id = str(filtercheckout_id)
    params["filter[checkout.id]"] = json_filtercheckout_id

    json_include: str | Unset = UNSET
    if not isinstance(include, Unset):
        json_include = include

    params["include"] = json_include

    json_filterpayout_id: str | Unset = UNSET
    if not isinstance(filterpayout_id, Unset):
        json_filterpayout_id = str(filterpayout_id)
    params["filter[payout.id]"] = json_filterpayout_id

    json_filteraccount_id: str | Unset = UNSET
    if not isinstance(filteraccount_id, Unset):
        json_filteraccount_id = str(filteraccount_id)
    params["filter[account.id]"] = json_filteraccount_id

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

    params["filter[amount.min]"] = filteramount_min

    params["filter[amount.max]"] = filteramount_max

    json_filterstatus: str | Unset = UNSET
    if not isinstance(filterstatus, Unset):
        json_filterstatus = filterstatus

    params["filter[status]"] = json_filterstatus

    json_filtertype: str | Unset = UNSET
    if not isinstance(filtertype, Unset):
        json_filtertype = filtertype

    params["filter[type]"] = json_filtertype

    params["filter[search]"] = filtersearch

    json_filterinstrument_type: str | Unset = UNSET
    if not isinstance(filterinstrument_type, Unset):
        json_filterinstrument_type = filterinstrument_type

    params["filter[instrument.type]"] = json_filterinstrument_type

    json_filterform_id: str | Unset = UNSET
    if not isinstance(filterform_id, Unset):
        json_filterform_id = str(filterform_id)
    params["filter[form.id]"] = json_filterform_id

    params["filter[external_id]"] = filterexternal_id

    json_fieldspayment: str | Unset = UNSET
    if not isinstance(fieldspayment, Unset):
        json_fieldspayment = fieldspayment

    params["fields[payment]"] = json_fieldspayment

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/payments",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ListPaymentsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListPaymentsResponse200.from_dict(response.json())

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
) -> Response[Error | ListPaymentsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: ListPaymentsPage | Unset = UNSET,
    sort: ListPaymentsSortType0 | Unset = "-created_at",
    filterid: UUID | Unset = UNSET,
    filterorg_key: str | Unset = UNSET,
    fields: ListPaymentsFields | Unset = UNSET,
    filterend_user_id: UUID | Unset = UNSET,
    filterform_response_id: UUID | Unset = UNSET,
    filtersubmission_id: UUID | Unset = UNSET,
    filterpayment_intent_id: str | Unset = UNSET,
    filterdonation_id: UUID | Unset = UNSET,
    filterremote_deposit_item_id: UUID | Unset = UNSET,
    filtercheckout_id: UUID | Unset = UNSET,
    include: ListPaymentsInclude | Unset = UNSET,
    filterpayout_id: UUID | Unset = UNSET,
    filteraccount_id: UUID | Unset = UNSET,
    filterauth_date: datetime.datetime | Unset = UNSET,
    filterauth_date_min: datetime.datetime | Unset = UNSET,
    filterauth_date_max: datetime.datetime | Unset = UNSET,
    filteramount_min: int | Unset = UNSET,
    filteramount_max: int | Unset = UNSET,
    filterstatus: ListPaymentsFilterstatus | Unset = UNSET,
    filtertype: ListPaymentsFiltertype | Unset = UNSET,
    filtersearch: str | Unset = UNSET,
    filterinstrument_type: ListPaymentsFilterinstrumentType | Unset = UNSET,
    filterform_id: UUID | Unset = UNSET,
    filterexternal_id: str | Unset = UNSET,
    fieldspayment: ListPaymentsFieldspayment | Unset = UNSET,
    accept: ListPaymentsAccept | Unset = "application/hal+json",
) -> Response[Error | ListPaymentsResponse200]:
    """List Payments

     Lists all Payments by Org

    Args:
        page (ListPaymentsPage | Unset):
        sort (ListPaymentsSortType0 | Unset):  Default: '-created_at'.
        filterid (UUID | Unset):
        filterorg_key (str | Unset):
        fields (ListPaymentsFields | Unset):
        filterend_user_id (UUID | Unset):
        filterform_response_id (UUID | Unset):
        filtersubmission_id (UUID | Unset):
        filterpayment_intent_id (str | Unset):
        filterdonation_id (UUID | Unset):
        filterremote_deposit_item_id (UUID | Unset):
        filtercheckout_id (UUID | Unset):
        include (ListPaymentsInclude | Unset):
        filterpayout_id (UUID | Unset):
        filteraccount_id (UUID | Unset):
        filterauth_date (datetime.datetime | Unset):
        filterauth_date_min (datetime.datetime | Unset):
        filterauth_date_max (datetime.datetime | Unset):
        filteramount_min (int | Unset):
        filteramount_max (int | Unset):
        filterstatus (ListPaymentsFilterstatus | Unset):
        filtertype (ListPaymentsFiltertype | Unset):
        filtersearch (str | Unset):
        filterinstrument_type (ListPaymentsFilterinstrumentType | Unset):
        filterform_id (UUID | Unset):
        filterexternal_id (str | Unset):
        fieldspayment (ListPaymentsFieldspayment | Unset):
        accept (ListPaymentsAccept | Unset):  Default: 'application/hal+json'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListPaymentsResponse200]
    """

    kwargs = _get_kwargs(
        page=page,
        sort=sort,
        filterid=filterid,
        filterorg_key=filterorg_key,
        fields=fields,
        filterend_user_id=filterend_user_id,
        filterform_response_id=filterform_response_id,
        filtersubmission_id=filtersubmission_id,
        filterpayment_intent_id=filterpayment_intent_id,
        filterdonation_id=filterdonation_id,
        filterremote_deposit_item_id=filterremote_deposit_item_id,
        filtercheckout_id=filtercheckout_id,
        include=include,
        filterpayout_id=filterpayout_id,
        filteraccount_id=filteraccount_id,
        filterauth_date=filterauth_date,
        filterauth_date_min=filterauth_date_min,
        filterauth_date_max=filterauth_date_max,
        filteramount_min=filteramount_min,
        filteramount_max=filteramount_max,
        filterstatus=filterstatus,
        filtertype=filtertype,
        filtersearch=filtersearch,
        filterinstrument_type=filterinstrument_type,
        filterform_id=filterform_id,
        filterexternal_id=filterexternal_id,
        fieldspayment=fieldspayment,
        accept=accept,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    page: ListPaymentsPage | Unset = UNSET,
    sort: ListPaymentsSortType0 | Unset = "-created_at",
    filterid: UUID | Unset = UNSET,
    filterorg_key: str | Unset = UNSET,
    fields: ListPaymentsFields | Unset = UNSET,
    filterend_user_id: UUID | Unset = UNSET,
    filterform_response_id: UUID | Unset = UNSET,
    filtersubmission_id: UUID | Unset = UNSET,
    filterpayment_intent_id: str | Unset = UNSET,
    filterdonation_id: UUID | Unset = UNSET,
    filterremote_deposit_item_id: UUID | Unset = UNSET,
    filtercheckout_id: UUID | Unset = UNSET,
    include: ListPaymentsInclude | Unset = UNSET,
    filterpayout_id: UUID | Unset = UNSET,
    filteraccount_id: UUID | Unset = UNSET,
    filterauth_date: datetime.datetime | Unset = UNSET,
    filterauth_date_min: datetime.datetime | Unset = UNSET,
    filterauth_date_max: datetime.datetime | Unset = UNSET,
    filteramount_min: int | Unset = UNSET,
    filteramount_max: int | Unset = UNSET,
    filterstatus: ListPaymentsFilterstatus | Unset = UNSET,
    filtertype: ListPaymentsFiltertype | Unset = UNSET,
    filtersearch: str | Unset = UNSET,
    filterinstrument_type: ListPaymentsFilterinstrumentType | Unset = UNSET,
    filterform_id: UUID | Unset = UNSET,
    filterexternal_id: str | Unset = UNSET,
    fieldspayment: ListPaymentsFieldspayment | Unset = UNSET,
    accept: ListPaymentsAccept | Unset = "application/hal+json",
) -> Error | ListPaymentsResponse200 | None:
    """List Payments

     Lists all Payments by Org

    Args:
        page (ListPaymentsPage | Unset):
        sort (ListPaymentsSortType0 | Unset):  Default: '-created_at'.
        filterid (UUID | Unset):
        filterorg_key (str | Unset):
        fields (ListPaymentsFields | Unset):
        filterend_user_id (UUID | Unset):
        filterform_response_id (UUID | Unset):
        filtersubmission_id (UUID | Unset):
        filterpayment_intent_id (str | Unset):
        filterdonation_id (UUID | Unset):
        filterremote_deposit_item_id (UUID | Unset):
        filtercheckout_id (UUID | Unset):
        include (ListPaymentsInclude | Unset):
        filterpayout_id (UUID | Unset):
        filteraccount_id (UUID | Unset):
        filterauth_date (datetime.datetime | Unset):
        filterauth_date_min (datetime.datetime | Unset):
        filterauth_date_max (datetime.datetime | Unset):
        filteramount_min (int | Unset):
        filteramount_max (int | Unset):
        filterstatus (ListPaymentsFilterstatus | Unset):
        filtertype (ListPaymentsFiltertype | Unset):
        filtersearch (str | Unset):
        filterinstrument_type (ListPaymentsFilterinstrumentType | Unset):
        filterform_id (UUID | Unset):
        filterexternal_id (str | Unset):
        fieldspayment (ListPaymentsFieldspayment | Unset):
        accept (ListPaymentsAccept | Unset):  Default: 'application/hal+json'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListPaymentsResponse200
    """

    return sync_detailed(
        client=client,
        page=page,
        sort=sort,
        filterid=filterid,
        filterorg_key=filterorg_key,
        fields=fields,
        filterend_user_id=filterend_user_id,
        filterform_response_id=filterform_response_id,
        filtersubmission_id=filtersubmission_id,
        filterpayment_intent_id=filterpayment_intent_id,
        filterdonation_id=filterdonation_id,
        filterremote_deposit_item_id=filterremote_deposit_item_id,
        filtercheckout_id=filtercheckout_id,
        include=include,
        filterpayout_id=filterpayout_id,
        filteraccount_id=filteraccount_id,
        filterauth_date=filterauth_date,
        filterauth_date_min=filterauth_date_min,
        filterauth_date_max=filterauth_date_max,
        filteramount_min=filteramount_min,
        filteramount_max=filteramount_max,
        filterstatus=filterstatus,
        filtertype=filtertype,
        filtersearch=filtersearch,
        filterinstrument_type=filterinstrument_type,
        filterform_id=filterform_id,
        filterexternal_id=filterexternal_id,
        fieldspayment=fieldspayment,
        accept=accept,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page: ListPaymentsPage | Unset = UNSET,
    sort: ListPaymentsSortType0 | Unset = "-created_at",
    filterid: UUID | Unset = UNSET,
    filterorg_key: str | Unset = UNSET,
    fields: ListPaymentsFields | Unset = UNSET,
    filterend_user_id: UUID | Unset = UNSET,
    filterform_response_id: UUID | Unset = UNSET,
    filtersubmission_id: UUID | Unset = UNSET,
    filterpayment_intent_id: str | Unset = UNSET,
    filterdonation_id: UUID | Unset = UNSET,
    filterremote_deposit_item_id: UUID | Unset = UNSET,
    filtercheckout_id: UUID | Unset = UNSET,
    include: ListPaymentsInclude | Unset = UNSET,
    filterpayout_id: UUID | Unset = UNSET,
    filteraccount_id: UUID | Unset = UNSET,
    filterauth_date: datetime.datetime | Unset = UNSET,
    filterauth_date_min: datetime.datetime | Unset = UNSET,
    filterauth_date_max: datetime.datetime | Unset = UNSET,
    filteramount_min: int | Unset = UNSET,
    filteramount_max: int | Unset = UNSET,
    filterstatus: ListPaymentsFilterstatus | Unset = UNSET,
    filtertype: ListPaymentsFiltertype | Unset = UNSET,
    filtersearch: str | Unset = UNSET,
    filterinstrument_type: ListPaymentsFilterinstrumentType | Unset = UNSET,
    filterform_id: UUID | Unset = UNSET,
    filterexternal_id: str | Unset = UNSET,
    fieldspayment: ListPaymentsFieldspayment | Unset = UNSET,
    accept: ListPaymentsAccept | Unset = "application/hal+json",
) -> Response[Error | ListPaymentsResponse200]:
    """List Payments

     Lists all Payments by Org

    Args:
        page (ListPaymentsPage | Unset):
        sort (ListPaymentsSortType0 | Unset):  Default: '-created_at'.
        filterid (UUID | Unset):
        filterorg_key (str | Unset):
        fields (ListPaymentsFields | Unset):
        filterend_user_id (UUID | Unset):
        filterform_response_id (UUID | Unset):
        filtersubmission_id (UUID | Unset):
        filterpayment_intent_id (str | Unset):
        filterdonation_id (UUID | Unset):
        filterremote_deposit_item_id (UUID | Unset):
        filtercheckout_id (UUID | Unset):
        include (ListPaymentsInclude | Unset):
        filterpayout_id (UUID | Unset):
        filteraccount_id (UUID | Unset):
        filterauth_date (datetime.datetime | Unset):
        filterauth_date_min (datetime.datetime | Unset):
        filterauth_date_max (datetime.datetime | Unset):
        filteramount_min (int | Unset):
        filteramount_max (int | Unset):
        filterstatus (ListPaymentsFilterstatus | Unset):
        filtertype (ListPaymentsFiltertype | Unset):
        filtersearch (str | Unset):
        filterinstrument_type (ListPaymentsFilterinstrumentType | Unset):
        filterform_id (UUID | Unset):
        filterexternal_id (str | Unset):
        fieldspayment (ListPaymentsFieldspayment | Unset):
        accept (ListPaymentsAccept | Unset):  Default: 'application/hal+json'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListPaymentsResponse200]
    """

    kwargs = _get_kwargs(
        page=page,
        sort=sort,
        filterid=filterid,
        filterorg_key=filterorg_key,
        fields=fields,
        filterend_user_id=filterend_user_id,
        filterform_response_id=filterform_response_id,
        filtersubmission_id=filtersubmission_id,
        filterpayment_intent_id=filterpayment_intent_id,
        filterdonation_id=filterdonation_id,
        filterremote_deposit_item_id=filterremote_deposit_item_id,
        filtercheckout_id=filtercheckout_id,
        include=include,
        filterpayout_id=filterpayout_id,
        filteraccount_id=filteraccount_id,
        filterauth_date=filterauth_date,
        filterauth_date_min=filterauth_date_min,
        filterauth_date_max=filterauth_date_max,
        filteramount_min=filteramount_min,
        filteramount_max=filteramount_max,
        filterstatus=filterstatus,
        filtertype=filtertype,
        filtersearch=filtersearch,
        filterinstrument_type=filterinstrument_type,
        filterform_id=filterform_id,
        filterexternal_id=filterexternal_id,
        fieldspayment=fieldspayment,
        accept=accept,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    page: ListPaymentsPage | Unset = UNSET,
    sort: ListPaymentsSortType0 | Unset = "-created_at",
    filterid: UUID | Unset = UNSET,
    filterorg_key: str | Unset = UNSET,
    fields: ListPaymentsFields | Unset = UNSET,
    filterend_user_id: UUID | Unset = UNSET,
    filterform_response_id: UUID | Unset = UNSET,
    filtersubmission_id: UUID | Unset = UNSET,
    filterpayment_intent_id: str | Unset = UNSET,
    filterdonation_id: UUID | Unset = UNSET,
    filterremote_deposit_item_id: UUID | Unset = UNSET,
    filtercheckout_id: UUID | Unset = UNSET,
    include: ListPaymentsInclude | Unset = UNSET,
    filterpayout_id: UUID | Unset = UNSET,
    filteraccount_id: UUID | Unset = UNSET,
    filterauth_date: datetime.datetime | Unset = UNSET,
    filterauth_date_min: datetime.datetime | Unset = UNSET,
    filterauth_date_max: datetime.datetime | Unset = UNSET,
    filteramount_min: int | Unset = UNSET,
    filteramount_max: int | Unset = UNSET,
    filterstatus: ListPaymentsFilterstatus | Unset = UNSET,
    filtertype: ListPaymentsFiltertype | Unset = UNSET,
    filtersearch: str | Unset = UNSET,
    filterinstrument_type: ListPaymentsFilterinstrumentType | Unset = UNSET,
    filterform_id: UUID | Unset = UNSET,
    filterexternal_id: str | Unset = UNSET,
    fieldspayment: ListPaymentsFieldspayment | Unset = UNSET,
    accept: ListPaymentsAccept | Unset = "application/hal+json",
) -> Error | ListPaymentsResponse200 | None:
    """List Payments

     Lists all Payments by Org

    Args:
        page (ListPaymentsPage | Unset):
        sort (ListPaymentsSortType0 | Unset):  Default: '-created_at'.
        filterid (UUID | Unset):
        filterorg_key (str | Unset):
        fields (ListPaymentsFields | Unset):
        filterend_user_id (UUID | Unset):
        filterform_response_id (UUID | Unset):
        filtersubmission_id (UUID | Unset):
        filterpayment_intent_id (str | Unset):
        filterdonation_id (UUID | Unset):
        filterremote_deposit_item_id (UUID | Unset):
        filtercheckout_id (UUID | Unset):
        include (ListPaymentsInclude | Unset):
        filterpayout_id (UUID | Unset):
        filteraccount_id (UUID | Unset):
        filterauth_date (datetime.datetime | Unset):
        filterauth_date_min (datetime.datetime | Unset):
        filterauth_date_max (datetime.datetime | Unset):
        filteramount_min (int | Unset):
        filteramount_max (int | Unset):
        filterstatus (ListPaymentsFilterstatus | Unset):
        filtertype (ListPaymentsFiltertype | Unset):
        filtersearch (str | Unset):
        filterinstrument_type (ListPaymentsFilterinstrumentType | Unset):
        filterform_id (UUID | Unset):
        filterexternal_id (str | Unset):
        fieldspayment (ListPaymentsFieldspayment | Unset):
        accept (ListPaymentsAccept | Unset):  Default: 'application/hal+json'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListPaymentsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            page=page,
            sort=sort,
            filterid=filterid,
            filterorg_key=filterorg_key,
            fields=fields,
            filterend_user_id=filterend_user_id,
            filterform_response_id=filterform_response_id,
            filtersubmission_id=filtersubmission_id,
            filterpayment_intent_id=filterpayment_intent_id,
            filterdonation_id=filterdonation_id,
            filterremote_deposit_item_id=filterremote_deposit_item_id,
            filtercheckout_id=filtercheckout_id,
            include=include,
            filterpayout_id=filterpayout_id,
            filteraccount_id=filteraccount_id,
            filterauth_date=filterauth_date,
            filterauth_date_min=filterauth_date_min,
            filterauth_date_max=filterauth_date_max,
            filteramount_min=filteramount_min,
            filteramount_max=filteramount_max,
            filterstatus=filterstatus,
            filtertype=filtertype,
            filtersearch=filtersearch,
            filterinstrument_type=filterinstrument_type,
            filterform_id=filterform_id,
            filterexternal_id=filterexternal_id,
            fieldspayment=fieldspayment,
            accept=accept,
        )
    ).parsed
