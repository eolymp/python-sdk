import datetime

from eolymp.annotations import mcp_pb2 as _mcp_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Connection(_message.Message):
    __slots__ = ("bot_id", "bot_username", "bot_name", "connected_at")
    BOT_ID_FIELD_NUMBER: _ClassVar[int]
    BOT_USERNAME_FIELD_NUMBER: _ClassVar[int]
    BOT_NAME_FIELD_NUMBER: _ClassVar[int]
    CONNECTED_AT_FIELD_NUMBER: _ClassVar[int]
    bot_id: str
    bot_username: str
    bot_name: str
    connected_at: _timestamp_pb2.Timestamp
    def __init__(self, bot_id: _Optional[str] = ..., bot_username: _Optional[str] = ..., bot_name: _Optional[str] = ..., connected_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class Chat(_message.Message):
    __slots__ = ("id", "title", "username", "type", "writable")
    class Type(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN_TYPE: _ClassVar[Chat.Type]
        CHANNEL: _ClassVar[Chat.Type]
        GROUP: _ClassVar[Chat.Type]
        SUPERGROUP: _ClassVar[Chat.Type]
    UNKNOWN_TYPE: Chat.Type
    CHANNEL: Chat.Type
    GROUP: Chat.Type
    SUPERGROUP: Chat.Type
    ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    USERNAME_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    WRITABLE_FIELD_NUMBER: _ClassVar[int]
    id: str
    title: str
    username: str
    type: Chat.Type
    writable: bool
    def __init__(self, id: _Optional[str] = ..., title: _Optional[str] = ..., username: _Optional[str] = ..., type: _Optional[_Union[Chat.Type, str]] = ..., writable: _Optional[bool] = ...) -> None: ...
