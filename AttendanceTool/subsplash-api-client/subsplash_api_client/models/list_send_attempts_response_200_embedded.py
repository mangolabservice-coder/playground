from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.send_attempt import SendAttempt


T = TypeVar("T", bound="ListSendAttemptsResponse200Embedded")


@_attrs_define
class ListSendAttemptsResponse200Embedded:
    """
    Attributes:
        send_attempts (list[SendAttempt] | Unset):
    """

    send_attempts: list[SendAttempt] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        send_attempts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.send_attempts, Unset):
            send_attempts = []
            for send_attempts_item_data in self.send_attempts:
                send_attempts_item = send_attempts_item_data.to_dict()
                send_attempts.append(send_attempts_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if send_attempts is not UNSET:
            field_dict["send-attempts"] = send_attempts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.send_attempt import SendAttempt

        d = dict(src_dict)
        _send_attempts = d.pop("send-attempts", UNSET)
        send_attempts: list[SendAttempt] | Unset = UNSET
        if _send_attempts is not UNSET:
            send_attempts = []
            for send_attempts_item_data in _send_attempts:
                send_attempts_item = SendAttempt.from_dict(send_attempts_item_data)

                send_attempts.append(send_attempts_item)

        list_send_attempts_response_200_embedded = cls(
            send_attempts=send_attempts,
        )

        list_send_attempts_response_200_embedded.additional_properties = d
        return list_send_attempts_response_200_embedded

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
