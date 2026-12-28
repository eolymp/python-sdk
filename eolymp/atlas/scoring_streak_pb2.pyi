import datetime

from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Streak(_message.Message):
    __slots__ = ("member_id", "current", "best", "last_day", "skips")
    MEMBER_ID_FIELD_NUMBER: _ClassVar[int]
    CURRENT_FIELD_NUMBER: _ClassVar[int]
    BEST_FIELD_NUMBER: _ClassVar[int]
    LAST_DAY_FIELD_NUMBER: _ClassVar[int]
    SKIPS_FIELD_NUMBER: _ClassVar[int]
    member_id: str
    current: int
    best: int
    last_day: _timestamp_pb2.Timestamp
    skips: int
    def __init__(self, member_id: _Optional[str] = ..., current: _Optional[int] = ..., best: _Optional[int] = ..., last_day: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., skips: _Optional[int] = ...) -> None: ...
