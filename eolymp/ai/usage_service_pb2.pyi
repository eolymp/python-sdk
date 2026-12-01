import datetime

from eolymp.annotations import audit_pb2 as _audit_pb2
from eolymp.annotations import http_pb2 as _http_pb2
from eolymp.annotations import namespace_pb2 as _namespace_pb2
from eolymp.annotations import ratelimit_pb2 as _ratelimit_pb2
from eolymp.annotations import scope_pb2 as _scope_pb2
from eolymp.wellknown import expression_pb2 as _expression_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class AggregateUsageInput(_message.Message):
    __slots__ = ("metric", "group_by", "range_start", "range_end", "filters")
    class Metric(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN_METRIC: _ClassVar[AggregateUsageInput.Metric]
        BILLED_TOKENS: _ClassVar[AggregateUsageInput.Metric]
        COMPLETIONS: _ClassVar[AggregateUsageInput.Metric]
    UNKNOWN_METRIC: AggregateUsageInput.Metric
    BILLED_TOKENS: AggregateUsageInput.Metric
    COMPLETIONS: AggregateUsageInput.Metric
    class Dimension(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN_DIMENSION: _ClassVar[AggregateUsageInput.Dimension]
        AGENT: _ClassVar[AggregateUsageInput.Dimension]
        USER_ID: _ClassVar[AggregateUsageInput.Dimension]
        RULE_ID: _ClassVar[AggregateUsageInput.Dimension]
        CREATED_AT: _ClassVar[AggregateUsageInput.Dimension]
        FEATURE: _ClassVar[AggregateUsageInput.Dimension]
    UNKNOWN_DIMENSION: AggregateUsageInput.Dimension
    AGENT: AggregateUsageInput.Dimension
    USER_ID: AggregateUsageInput.Dimension
    RULE_ID: AggregateUsageInput.Dimension
    CREATED_AT: AggregateUsageInput.Dimension
    FEATURE: AggregateUsageInput.Dimension
    class Filter(_message.Message):
        __slots__ = ("agent", "user_id", "rule_id", "feature")
        AGENT_FIELD_NUMBER: _ClassVar[int]
        USER_ID_FIELD_NUMBER: _ClassVar[int]
        RULE_ID_FIELD_NUMBER: _ClassVar[int]
        FEATURE_FIELD_NUMBER: _ClassVar[int]
        agent: _containers.RepeatedCompositeFieldContainer[_expression_pb2.ExpressionEnum]
        user_id: _containers.RepeatedCompositeFieldContainer[_expression_pb2.ExpressionID]
        rule_id: _containers.RepeatedCompositeFieldContainer[_expression_pb2.ExpressionID]
        feature: _containers.RepeatedCompositeFieldContainer[_expression_pb2.ExpressionEnum]
        def __init__(self, agent: _Optional[_Iterable[_Union[_expression_pb2.ExpressionEnum, _Mapping]]] = ..., user_id: _Optional[_Iterable[_Union[_expression_pb2.ExpressionID, _Mapping]]] = ..., rule_id: _Optional[_Iterable[_Union[_expression_pb2.ExpressionID, _Mapping]]] = ..., feature: _Optional[_Iterable[_Union[_expression_pb2.ExpressionEnum, _Mapping]]] = ...) -> None: ...
    METRIC_FIELD_NUMBER: _ClassVar[int]
    GROUP_BY_FIELD_NUMBER: _ClassVar[int]
    RANGE_START_FIELD_NUMBER: _ClassVar[int]
    RANGE_END_FIELD_NUMBER: _ClassVar[int]
    FILTERS_FIELD_NUMBER: _ClassVar[int]
    metric: AggregateUsageInput.Metric
    group_by: _containers.RepeatedScalarFieldContainer[AggregateUsageInput.Dimension]
    range_start: _timestamp_pb2.Timestamp
    range_end: _timestamp_pb2.Timestamp
    filters: AggregateUsageInput.Filter
    def __init__(self, metric: _Optional[_Union[AggregateUsageInput.Metric, str]] = ..., group_by: _Optional[_Iterable[_Union[AggregateUsageInput.Dimension, str]]] = ..., range_start: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., range_end: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., filters: _Optional[_Union[AggregateUsageInput.Filter, _Mapping]] = ...) -> None: ...

class AggregateUsageOutput(_message.Message):
    __slots__ = ("buckets",)
    class Bucket(_message.Message):
        __slots__ = ("dimensions", "value")
        DIMENSIONS_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        dimensions: _containers.RepeatedScalarFieldContainer[str]
        value: int
        def __init__(self, dimensions: _Optional[_Iterable[str]] = ..., value: _Optional[int] = ...) -> None: ...
    BUCKETS_FIELD_NUMBER: _ClassVar[int]
    buckets: _containers.RepeatedCompositeFieldContainer[AggregateUsageOutput.Bucket]
    def __init__(self, buckets: _Optional[_Iterable[_Union[AggregateUsageOutput.Bucket, _Mapping]]] = ...) -> None: ...

class DescribeTokenUsageInput(_message.Message):
    __slots__ = ("period_start", "period_end")
    PERIOD_START_FIELD_NUMBER: _ClassVar[int]
    PERIOD_END_FIELD_NUMBER: _ClassVar[int]
    period_start: _timestamp_pb2.Timestamp
    period_end: _timestamp_pb2.Timestamp
    def __init__(self, period_start: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., period_end: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class DescribeTokenUsageOutput(_message.Message):
    __slots__ = ("billed_tokens", "completions")
    BILLED_TOKENS_FIELD_NUMBER: _ClassVar[int]
    COMPLETIONS_FIELD_NUMBER: _ClassVar[int]
    billed_tokens: int
    completions: int
    def __init__(self, billed_tokens: _Optional[int] = ..., completions: _Optional[int] = ...) -> None: ...
