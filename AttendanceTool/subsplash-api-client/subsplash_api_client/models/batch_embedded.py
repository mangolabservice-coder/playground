from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.batch_embedded_committed_by import BatchEmbeddedCommittedBy
    from ..models.batch_embedded_org import BatchEmbeddedOrg
    from ..models.batch_embedded_remote_deposit import BatchEmbeddedRemoteDeposit


T = TypeVar("T", bound="BatchEmbedded")


@_attrs_define
class BatchEmbedded:
    """The embedded resources on a batch.

    Attributes:
        committed_by (BatchEmbeddedCommittedBy | Unset): Client account this batch was committed by.
        org (BatchEmbeddedOrg | Unset): The organization this batch belongs to.
        remote_deposit (BatchEmbeddedRemoteDeposit | Unset): Remote deposit this batch belongs to.
    """

    committed_by: BatchEmbeddedCommittedBy | Unset = UNSET
    org: BatchEmbeddedOrg | Unset = UNSET
    remote_deposit: BatchEmbeddedRemoteDeposit | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        committed_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.committed_by, Unset):
            committed_by = self.committed_by.to_dict()

        org: dict[str, Any] | Unset = UNSET
        if not isinstance(self.org, Unset):
            org = self.org.to_dict()

        remote_deposit: dict[str, Any] | Unset = UNSET
        if not isinstance(self.remote_deposit, Unset):
            remote_deposit = self.remote_deposit.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if committed_by is not UNSET:
            field_dict["committed-by"] = committed_by
        if org is not UNSET:
            field_dict["org"] = org
        if remote_deposit is not UNSET:
            field_dict["remote-deposit"] = remote_deposit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.batch_embedded_committed_by import BatchEmbeddedCommittedBy
        from ..models.batch_embedded_org import BatchEmbeddedOrg
        from ..models.batch_embedded_remote_deposit import BatchEmbeddedRemoteDeposit

        d = dict(src_dict)
        _committed_by = d.pop("committed-by", UNSET)
        committed_by: BatchEmbeddedCommittedBy | Unset
        if isinstance(_committed_by, Unset):
            committed_by = UNSET
        else:
            committed_by = BatchEmbeddedCommittedBy.from_dict(_committed_by)

        _org = d.pop("org", UNSET)
        org: BatchEmbeddedOrg | Unset
        if isinstance(_org, Unset):
            org = UNSET
        else:
            org = BatchEmbeddedOrg.from_dict(_org)

        _remote_deposit = d.pop("remote-deposit", UNSET)
        remote_deposit: BatchEmbeddedRemoteDeposit | Unset
        if isinstance(_remote_deposit, Unset):
            remote_deposit = UNSET
        else:
            remote_deposit = BatchEmbeddedRemoteDeposit.from_dict(_remote_deposit)

        batch_embedded = cls(
            committed_by=committed_by,
            org=org,
            remote_deposit=remote_deposit,
        )

        batch_embedded.additional_properties = d
        return batch_embedded

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
