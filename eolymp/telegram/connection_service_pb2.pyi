from eolymp.annotations import audit_pb2 as _audit_pb2
from eolymp.annotations import http_pb2 as _http_pb2
from eolymp.annotations import namespace_pb2 as _namespace_pb2
from eolymp.annotations import ratelimit_pb2 as _ratelimit_pb2
from eolymp.annotations import scope_pb2 as _scope_pb2
from eolymp.telegram import connection_pb2 as _connection_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class DescribeConnectionInput(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DescribeConnectionOutput(_message.Message):
    __slots__ = ("connection",)
    CONNECTION_FIELD_NUMBER: _ClassVar[int]
    connection: _connection_pb2.Connection
    def __init__(self, connection: _Optional[_Union[_connection_pb2.Connection, _Mapping]] = ...) -> None: ...

class CreateConnectionInput(_message.Message):
    __slots__ = ("token",)
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    token: str
    def __init__(self, token: _Optional[str] = ...) -> None: ...

class CreateConnectionOutput(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DeleteConnectionInput(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DeleteConnectionOutput(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DescribeChatInput(_message.Message):
    __slots__ = ("chat",)
    CHAT_FIELD_NUMBER: _ClassVar[int]
    chat: str
    def __init__(self, chat: _Optional[str] = ...) -> None: ...

class DescribeChatOutput(_message.Message):
    __slots__ = ("chat",)
    CHAT_FIELD_NUMBER: _ClassVar[int]
    chat: _connection_pb2.Chat
    def __init__(self, chat: _Optional[_Union[_connection_pb2.Chat, _Mapping]] = ...) -> None: ...
