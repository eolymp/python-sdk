import datetime

from eolymp.annotations import mcp_pb2 as _mcp_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Battle(_message.Message):
    __slots__ = ("id", "resource_link", "space_link", "host_id", "status", "topics", "difficulty", "problem_count", "duration", "participants", "participants_limit", "created_at", "starts_at", "ends_at")
    class Status(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN_STATUS: _ClassVar[Battle.Status]
        LOBBY: _ClassVar[Battle.Status]
        STARTING: _ClassVar[Battle.Status]
        RUNNING: _ClassVar[Battle.Status]
        FINISHED: _ClassVar[Battle.Status]
        CANCELLED: _ClassVar[Battle.Status]
    UNKNOWN_STATUS: Battle.Status
    LOBBY: Battle.Status
    STARTING: Battle.Status
    RUNNING: Battle.Status
    FINISHED: Battle.Status
    CANCELLED: Battle.Status
    class Difficulty(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN_DIFFICULTY: _ClassVar[Battle.Difficulty]
        EASY: _ClassVar[Battle.Difficulty]
        MEDIUM: _ClassVar[Battle.Difficulty]
        HARD: _ClassVar[Battle.Difficulty]
    UNKNOWN_DIFFICULTY: Battle.Difficulty
    EASY: Battle.Difficulty
    MEDIUM: Battle.Difficulty
    HARD: Battle.Difficulty
    class Patch(_message.Message):
        __slots__ = ("topics", "unset_topics", "difficulty", "problem_count", "duration")
        TOPICS_FIELD_NUMBER: _ClassVar[int]
        UNSET_TOPICS_FIELD_NUMBER: _ClassVar[int]
        DIFFICULTY_FIELD_NUMBER: _ClassVar[int]
        PROBLEM_COUNT_FIELD_NUMBER: _ClassVar[int]
        DURATION_FIELD_NUMBER: _ClassVar[int]
        topics: _containers.RepeatedScalarFieldContainer[str]
        unset_topics: bool
        difficulty: Battle.Difficulty
        problem_count: int
        duration: int
        def __init__(self, topics: _Optional[_Iterable[str]] = ..., unset_topics: _Optional[bool] = ..., difficulty: _Optional[_Union[Battle.Difficulty, str]] = ..., problem_count: _Optional[int] = ..., duration: _Optional[int] = ...) -> None: ...
    class Participant(_message.Message):
        __slots__ = ("member_id", "joined_at", "rank", "solved_count", "last_solved_at", "results")
        class Result(_message.Message):
            __slots__ = ("problem_id", "attempts", "solved_at")
            PROBLEM_ID_FIELD_NUMBER: _ClassVar[int]
            ATTEMPTS_FIELD_NUMBER: _ClassVar[int]
            SOLVED_AT_FIELD_NUMBER: _ClassVar[int]
            problem_id: str
            attempts: int
            solved_at: _timestamp_pb2.Timestamp
            def __init__(self, problem_id: _Optional[str] = ..., attempts: _Optional[int] = ..., solved_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...
        MEMBER_ID_FIELD_NUMBER: _ClassVar[int]
        JOINED_AT_FIELD_NUMBER: _ClassVar[int]
        RANK_FIELD_NUMBER: _ClassVar[int]
        SOLVED_COUNT_FIELD_NUMBER: _ClassVar[int]
        LAST_SOLVED_AT_FIELD_NUMBER: _ClassVar[int]
        RESULTS_FIELD_NUMBER: _ClassVar[int]
        member_id: str
        joined_at: _timestamp_pb2.Timestamp
        rank: int
        solved_count: int
        last_solved_at: _timestamp_pb2.Timestamp
        results: _containers.RepeatedCompositeFieldContainer[Battle.Participant.Result]
        def __init__(self, member_id: _Optional[str] = ..., joined_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., rank: _Optional[int] = ..., solved_count: _Optional[int] = ..., last_solved_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., results: _Optional[_Iterable[_Union[Battle.Participant.Result, _Mapping]]] = ...) -> None: ...
    ID_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_LINK_FIELD_NUMBER: _ClassVar[int]
    SPACE_LINK_FIELD_NUMBER: _ClassVar[int]
    HOST_ID_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    TOPICS_FIELD_NUMBER: _ClassVar[int]
    DIFFICULTY_FIELD_NUMBER: _ClassVar[int]
    PROBLEM_COUNT_FIELD_NUMBER: _ClassVar[int]
    DURATION_FIELD_NUMBER: _ClassVar[int]
    PARTICIPANTS_FIELD_NUMBER: _ClassVar[int]
    PARTICIPANTS_LIMIT_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    STARTS_AT_FIELD_NUMBER: _ClassVar[int]
    ENDS_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    resource_link: str
    space_link: str
    host_id: str
    status: Battle.Status
    topics: _containers.RepeatedScalarFieldContainer[str]
    difficulty: Battle.Difficulty
    problem_count: int
    duration: int
    participants: _containers.RepeatedCompositeFieldContainer[Battle.Participant]
    participants_limit: int
    created_at: _timestamp_pb2.Timestamp
    starts_at: _timestamp_pb2.Timestamp
    ends_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., resource_link: _Optional[str] = ..., space_link: _Optional[str] = ..., host_id: _Optional[str] = ..., status: _Optional[_Union[Battle.Status, str]] = ..., topics: _Optional[_Iterable[str]] = ..., difficulty: _Optional[_Union[Battle.Difficulty, str]] = ..., problem_count: _Optional[int] = ..., duration: _Optional[int] = ..., participants: _Optional[_Iterable[_Union[Battle.Participant, _Mapping]]] = ..., participants_limit: _Optional[int] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., starts_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., ends_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...
