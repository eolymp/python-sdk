import datetime

from eolymp.annotations import mcp_pb2 as _mcp_pb2
from eolymp.automation import action_pb2 as _action_pb2
from eolymp.automation import condition_pb2 as _condition_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Rule(_message.Message):
    __slots__ = ("id", "name", "trigger", "conditions", "inactive", "dry_run", "label", "schedule", "trigger_count", "actions", "created_at", "updated_at")
    class Trigger(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN_TRIGGER: _ClassVar[Rule.Trigger]
        SUBMISSION_COMPLETED: _ClassVar[Rule.Trigger]
        SCORE_CHANGED: _ClassVar[Rule.Trigger]
        PARTICIPANT_REGISTERED: _ClassVar[Rule.Trigger]
        PARTICIPANT_CHANGED: _ClassVar[Rule.Trigger]
        TICKET_CHANGED: _ClassVar[Rule.Trigger]
        COMMENT_ADDED: _ClassVar[Rule.Trigger]
        MEMBER_CHANGED: _ClassVar[Rule.Trigger]
        STUDENT_CHANGED: _ClassVar[Rule.Trigger]
        ASSIGNMENT_CHANGED: _ClassVar[Rule.Trigger]
        PARTICIPANT_FINALIZED: _ClassVar[Rule.Trigger]
        CONTEST_FINALIZED: _ClassVar[Rule.Trigger]
        CONTEST_SUBMISSION_COMPLETED: _ClassVar[Rule.Trigger]
        SUGGESTION_CHANGED: _ClassVar[Rule.Trigger]
        CONTEST_ACTION: _ClassVar[Rule.Trigger]
        MEMBER_ACTION: _ClassVar[Rule.Trigger]
        SCHEDULED: _ClassVar[Rule.Trigger]
        STATEMENT_CHANGED: _ClassVar[Rule.Trigger]
        PROBLEM_ACTION: _ClassVar[Rule.Trigger]
        POST_CHANGED: _ClassVar[Rule.Trigger]
        FRAGMENT_CHANGED: _ClassVar[Rule.Trigger]
        EDITORIAL_CHANGED: _ClassVar[Rule.Trigger]
        ORDER_CHANGED: _ClassVar[Rule.Trigger]
    UNKNOWN_TRIGGER: Rule.Trigger
    SUBMISSION_COMPLETED: Rule.Trigger
    SCORE_CHANGED: Rule.Trigger
    PARTICIPANT_REGISTERED: Rule.Trigger
    PARTICIPANT_CHANGED: Rule.Trigger
    TICKET_CHANGED: Rule.Trigger
    COMMENT_ADDED: Rule.Trigger
    MEMBER_CHANGED: Rule.Trigger
    STUDENT_CHANGED: Rule.Trigger
    ASSIGNMENT_CHANGED: Rule.Trigger
    PARTICIPANT_FINALIZED: Rule.Trigger
    CONTEST_FINALIZED: Rule.Trigger
    CONTEST_SUBMISSION_COMPLETED: Rule.Trigger
    SUGGESTION_CHANGED: Rule.Trigger
    CONTEST_ACTION: Rule.Trigger
    MEMBER_ACTION: Rule.Trigger
    SCHEDULED: Rule.Trigger
    STATEMENT_CHANGED: Rule.Trigger
    PROBLEM_ACTION: Rule.Trigger
    POST_CHANGED: Rule.Trigger
    FRAGMENT_CHANGED: Rule.Trigger
    EDITORIAL_CHANGED: Rule.Trigger
    ORDER_CHANGED: Rule.Trigger
    class Schedule(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN_SCHEDULE: _ClassVar[Rule.Schedule]
        HOURLY: _ClassVar[Rule.Schedule]
        DAILY: _ClassVar[Rule.Schedule]
    UNKNOWN_SCHEDULE: Rule.Schedule
    HOURLY: Rule.Schedule
    DAILY: Rule.Schedule
    class Patch(_message.Message):
        __slots__ = ("name", "trigger", "conditions", "unset_conditions", "inactive", "dry_run", "label", "schedule", "actions")
        NAME_FIELD_NUMBER: _ClassVar[int]
        TRIGGER_FIELD_NUMBER: _ClassVar[int]
        CONDITIONS_FIELD_NUMBER: _ClassVar[int]
        UNSET_CONDITIONS_FIELD_NUMBER: _ClassVar[int]
        INACTIVE_FIELD_NUMBER: _ClassVar[int]
        DRY_RUN_FIELD_NUMBER: _ClassVar[int]
        LABEL_FIELD_NUMBER: _ClassVar[int]
        SCHEDULE_FIELD_NUMBER: _ClassVar[int]
        ACTIONS_FIELD_NUMBER: _ClassVar[int]
        name: str
        trigger: Rule.Trigger
        conditions: _containers.RepeatedCompositeFieldContainer[_condition_pb2.Condition]
        unset_conditions: bool
        inactive: bool
        dry_run: bool
        label: str
        schedule: Rule.Schedule
        actions: _containers.RepeatedCompositeFieldContainer[_action_pb2.Action]
        def __init__(self, name: _Optional[str] = ..., trigger: _Optional[_Union[Rule.Trigger, str]] = ..., conditions: _Optional[_Iterable[_Union[_condition_pb2.Condition, _Mapping]]] = ..., unset_conditions: _Optional[bool] = ..., inactive: _Optional[bool] = ..., dry_run: _Optional[bool] = ..., label: _Optional[str] = ..., schedule: _Optional[_Union[Rule.Schedule, str]] = ..., actions: _Optional[_Iterable[_Union[_action_pb2.Action, _Mapping]]] = ...) -> None: ...
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    TRIGGER_FIELD_NUMBER: _ClassVar[int]
    CONDITIONS_FIELD_NUMBER: _ClassVar[int]
    INACTIVE_FIELD_NUMBER: _ClassVar[int]
    DRY_RUN_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    SCHEDULE_FIELD_NUMBER: _ClassVar[int]
    TRIGGER_COUNT_FIELD_NUMBER: _ClassVar[int]
    ACTIONS_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    trigger: Rule.Trigger
    conditions: _containers.RepeatedCompositeFieldContainer[_condition_pb2.Condition]
    inactive: bool
    dry_run: bool
    label: str
    schedule: Rule.Schedule
    trigger_count: int
    actions: _containers.RepeatedCompositeFieldContainer[_action_pb2.Action]
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., trigger: _Optional[_Union[Rule.Trigger, str]] = ..., conditions: _Optional[_Iterable[_Union[_condition_pb2.Condition, _Mapping]]] = ..., inactive: _Optional[bool] = ..., dry_run: _Optional[bool] = ..., label: _Optional[str] = ..., schedule: _Optional[_Union[Rule.Schedule, str]] = ..., trigger_count: _Optional[int] = ..., actions: _Optional[_Iterable[_Union[_action_pb2.Action, _Mapping]]] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...
