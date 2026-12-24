import datetime

from eolymp.annotations import mcp_pb2 as _mcp_pb2
from eolymp.atlas import submission_pb2 as _submission_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Submission(_message.Message):
    __slots__ = ("id", "battle_id", "problem_id", "member_id", "submitted_at", "runtime", "source", "status", "verdict", "percentage", "error_url", "time_usage", "time_limit", "memory_usage", "groups")
    class Extra(_message.Message):
        __slots__ = ()
        class Field(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            UNKNOWN_EXTRA: _ClassVar[Submission.Extra.Field]
            SOURCE: _ClassVar[Submission.Extra.Field]
            GROUPS: _ClassVar[Submission.Extra.Field]
        UNKNOWN_EXTRA: Submission.Extra.Field
        SOURCE: Submission.Extra.Field
        GROUPS: Submission.Extra.Field
        def __init__(self) -> None: ...
    ID_FIELD_NUMBER: _ClassVar[int]
    BATTLE_ID_FIELD_NUMBER: _ClassVar[int]
    PROBLEM_ID_FIELD_NUMBER: _ClassVar[int]
    MEMBER_ID_FIELD_NUMBER: _ClassVar[int]
    SUBMITTED_AT_FIELD_NUMBER: _ClassVar[int]
    RUNTIME_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    VERDICT_FIELD_NUMBER: _ClassVar[int]
    PERCENTAGE_FIELD_NUMBER: _ClassVar[int]
    ERROR_URL_FIELD_NUMBER: _ClassVar[int]
    TIME_USAGE_FIELD_NUMBER: _ClassVar[int]
    TIME_LIMIT_FIELD_NUMBER: _ClassVar[int]
    MEMORY_USAGE_FIELD_NUMBER: _ClassVar[int]
    GROUPS_FIELD_NUMBER: _ClassVar[int]
    id: str
    battle_id: str
    problem_id: str
    member_id: str
    submitted_at: _timestamp_pb2.Timestamp
    runtime: str
    source: str
    status: _submission_pb2.Submission.Status
    verdict: _submission_pb2.Submission.Verdict
    percentage: float
    error_url: str
    time_usage: int
    time_limit: int
    memory_usage: int
    groups: _containers.RepeatedCompositeFieldContainer[_submission_pb2.Submission.Group]
    def __init__(self, id: _Optional[str] = ..., battle_id: _Optional[str] = ..., problem_id: _Optional[str] = ..., member_id: _Optional[str] = ..., submitted_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., runtime: _Optional[str] = ..., source: _Optional[str] = ..., status: _Optional[_Union[_submission_pb2.Submission.Status, str]] = ..., verdict: _Optional[_Union[_submission_pb2.Submission.Verdict, str]] = ..., percentage: _Optional[float] = ..., error_url: _Optional[str] = ..., time_usage: _Optional[int] = ..., time_limit: _Optional[int] = ..., memory_usage: _Optional[int] = ..., groups: _Optional[_Iterable[_Union[_submission_pb2.Submission.Group, _Mapping]]] = ...) -> None: ...
