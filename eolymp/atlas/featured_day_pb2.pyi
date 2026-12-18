import datetime

from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class FeaturedDay(_message.Message):
    __slots__ = ("day", "problem_id", "solved", "percentage", "solved_count", "solvers")
    class Solver(_message.Message):
        __slots__ = ("member_id", "solved_at")
        MEMBER_ID_FIELD_NUMBER: _ClassVar[int]
        SOLVED_AT_FIELD_NUMBER: _ClassVar[int]
        member_id: str
        solved_at: _timestamp_pb2.Timestamp
        def __init__(self, member_id: _Optional[str] = ..., solved_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...
    DAY_FIELD_NUMBER: _ClassVar[int]
    PROBLEM_ID_FIELD_NUMBER: _ClassVar[int]
    SOLVED_FIELD_NUMBER: _ClassVar[int]
    PERCENTAGE_FIELD_NUMBER: _ClassVar[int]
    SOLVED_COUNT_FIELD_NUMBER: _ClassVar[int]
    SOLVERS_FIELD_NUMBER: _ClassVar[int]
    day: _timestamp_pb2.Timestamp
    problem_id: str
    solved: bool
    percentage: float
    solved_count: int
    solvers: _containers.RepeatedCompositeFieldContainer[FeaturedDay.Solver]
    def __init__(self, day: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., problem_id: _Optional[str] = ..., solved: _Optional[bool] = ..., percentage: _Optional[float] = ..., solved_count: _Optional[int] = ..., solvers: _Optional[_Iterable[_Union[FeaturedDay.Solver, _Mapping]]] = ...) -> None: ...
