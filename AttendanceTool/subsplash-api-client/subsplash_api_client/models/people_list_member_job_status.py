from typing import Literal, cast

PeopleListMemberJobStatus = Literal["complete", "failed", "in_progress", "ready_to_start"]

PEOPLE_LIST_MEMBER_JOB_STATUS_VALUES: set[PeopleListMemberJobStatus] = {
    "complete",
    "failed",
    "in_progress",
    "ready_to_start",
}


def check_people_list_member_job_status(value: str) -> PeopleListMemberJobStatus:
    if value in PEOPLE_LIST_MEMBER_JOB_STATUS_VALUES:
        return cast(PeopleListMemberJobStatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PEOPLE_LIST_MEMBER_JOB_STATUS_VALUES!r}")
