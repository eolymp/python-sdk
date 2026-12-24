from eolymp.annotations import audit_pb2 as _audit_pb2
from eolymp.annotations import http_pb2 as _http_pb2
from eolymp.annotations import namespace_pb2 as _namespace_pb2
from eolymp.annotations import ratelimit_pb2 as _ratelimit_pb2
from eolymp.annotations import scope_pb2 as _scope_pb2
from eolymp.battle import battle_pb2 as _battle_pb2
from eolymp.wellknown import expression_pb2 as _expression_pb2
from eolymp.wellknown import watch_pb2 as _watch_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class CreateBattleInput(_message.Message):
    __slots__ = ("battle",)
    BATTLE_FIELD_NUMBER: _ClassVar[int]
    battle: _battle_pb2.Battle
    def __init__(self, battle: _Optional[_Union[_battle_pb2.Battle, _Mapping]] = ...) -> None: ...

class CreateBattleOutput(_message.Message):
    __slots__ = ("battle_id",)
    BATTLE_ID_FIELD_NUMBER: _ClassVar[int]
    battle_id: str
    def __init__(self, battle_id: _Optional[str] = ...) -> None: ...

class UpdateBattleInput(_message.Message):
    __slots__ = ("battle_id", "battle")
    BATTLE_ID_FIELD_NUMBER: _ClassVar[int]
    BATTLE_FIELD_NUMBER: _ClassVar[int]
    battle_id: str
    battle: _battle_pb2.Battle.Patch
    def __init__(self, battle_id: _Optional[str] = ..., battle: _Optional[_Union[_battle_pb2.Battle.Patch, _Mapping]] = ...) -> None: ...

class UpdateBattleOutput(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DescribeBattleInput(_message.Message):
    __slots__ = ("battle_id",)
    BATTLE_ID_FIELD_NUMBER: _ClassVar[int]
    battle_id: str
    def __init__(self, battle_id: _Optional[str] = ...) -> None: ...

class DescribeBattleOutput(_message.Message):
    __slots__ = ("battle",)
    BATTLE_FIELD_NUMBER: _ClassVar[int]
    battle: _battle_pb2.Battle
    def __init__(self, battle: _Optional[_Union[_battle_pb2.Battle, _Mapping]] = ...) -> None: ...

class ListBattlesInput(_message.Message):
    __slots__ = ("offset", "size", "filters")
    class Filter(_message.Message):
        __slots__ = ("id", "host_id", "status", "created_at")
        ID_FIELD_NUMBER: _ClassVar[int]
        HOST_ID_FIELD_NUMBER: _ClassVar[int]
        STATUS_FIELD_NUMBER: _ClassVar[int]
        CREATED_AT_FIELD_NUMBER: _ClassVar[int]
        id: _containers.RepeatedCompositeFieldContainer[_expression_pb2.ExpressionID]
        host_id: _containers.RepeatedCompositeFieldContainer[_expression_pb2.ExpressionID]
        status: _containers.RepeatedCompositeFieldContainer[_expression_pb2.ExpressionEnum]
        created_at: _containers.RepeatedCompositeFieldContainer[_expression_pb2.ExpressionTimestamp]
        def __init__(self, id: _Optional[_Iterable[_Union[_expression_pb2.ExpressionID, _Mapping]]] = ..., host_id: _Optional[_Iterable[_Union[_expression_pb2.ExpressionID, _Mapping]]] = ..., status: _Optional[_Iterable[_Union[_expression_pb2.ExpressionEnum, _Mapping]]] = ..., created_at: _Optional[_Iterable[_Union[_expression_pb2.ExpressionTimestamp, _Mapping]]] = ...) -> None: ...
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    FILTERS_FIELD_NUMBER: _ClassVar[int]
    offset: int
    size: int
    filters: ListBattlesInput.Filter
    def __init__(self, offset: _Optional[int] = ..., size: _Optional[int] = ..., filters: _Optional[_Union[ListBattlesInput.Filter, _Mapping]] = ...) -> None: ...

class ListBattlesOutput(_message.Message):
    __slots__ = ("total", "items")
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    total: int
    items: _containers.RepeatedCompositeFieldContainer[_battle_pb2.Battle]
    def __init__(self, total: _Optional[int] = ..., items: _Optional[_Iterable[_Union[_battle_pb2.Battle, _Mapping]]] = ...) -> None: ...

class WatchBattleInput(_message.Message):
    __slots__ = ("battle_id",)
    BATTLE_ID_FIELD_NUMBER: _ClassVar[int]
    battle_id: str
    def __init__(self, battle_id: _Optional[str] = ...) -> None: ...

class WatchBattleOutput(_message.Message):
    __slots__ = ("event", "battle")
    EVENT_FIELD_NUMBER: _ClassVar[int]
    BATTLE_FIELD_NUMBER: _ClassVar[int]
    event: _watch_pb2.WatchEventType
    battle: _battle_pb2.Battle
    def __init__(self, event: _Optional[_Union[_watch_pb2.WatchEventType, str]] = ..., battle: _Optional[_Union[_battle_pb2.Battle, _Mapping]] = ...) -> None: ...

class JoinBattleInput(_message.Message):
    __slots__ = ("battle_id",)
    BATTLE_ID_FIELD_NUMBER: _ClassVar[int]
    battle_id: str
    def __init__(self, battle_id: _Optional[str] = ...) -> None: ...

class JoinBattleOutput(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class LeaveBattleInput(_message.Message):
    __slots__ = ("battle_id",)
    BATTLE_ID_FIELD_NUMBER: _ClassVar[int]
    battle_id: str
    def __init__(self, battle_id: _Optional[str] = ...) -> None: ...

class LeaveBattleOutput(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StartBattleInput(_message.Message):
    __slots__ = ("battle_id",)
    BATTLE_ID_FIELD_NUMBER: _ClassVar[int]
    battle_id: str
    def __init__(self, battle_id: _Optional[str] = ...) -> None: ...

class StartBattleOutput(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...
