from eolymp.annotations import audit_pb2 as _audit_pb2
from eolymp.annotations import http_pb2 as _http_pb2
from eolymp.annotations import namespace_pb2 as _namespace_pb2
from eolymp.annotations import ratelimit_pb2 as _ratelimit_pb2
from eolymp.annotations import scope_pb2 as _scope_pb2
from eolymp.community import wrapup_pb2 as _wrapup_pb2
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class DescribeWrapupInput(_message.Message):
    __slots__ = ("member_id",)
    MEMBER_ID_FIELD_NUMBER: _ClassVar[int]
    member_id: str
    def __init__(self, member_id: _Optional[str] = ...) -> None: ...

class DescribeWrapupOutput(_message.Message):
    __slots__ = ("wrapup",)
    WRAPUP_FIELD_NUMBER: _ClassVar[int]
    wrapup: _wrapup_pb2.Wrapup
    def __init__(self, wrapup: _Optional[_Union[_wrapup_pb2.Wrapup, _Mapping]] = ...) -> None: ...
