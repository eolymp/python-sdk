from eolymp.ecm import content_pb2 as _content_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Message(_message.Message):
    __slots__ = ("content", "embeds")
    class Embed(_message.Message):
        __slots__ = ("title", "description", "url", "image_url")
        TITLE_FIELD_NUMBER: _ClassVar[int]
        DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
        URL_FIELD_NUMBER: _ClassVar[int]
        IMAGE_URL_FIELD_NUMBER: _ClassVar[int]
        title: str
        description: _content_pb2.Content
        url: str
        image_url: str
        def __init__(self, title: _Optional[str] = ..., description: _Optional[_Union[_content_pb2.Content, _Mapping]] = ..., url: _Optional[str] = ..., image_url: _Optional[str] = ...) -> None: ...
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    EMBEDS_FIELD_NUMBER: _ClassVar[int]
    content: _content_pb2.Content
    embeds: _containers.RepeatedCompositeFieldContainer[Message.Embed]
    def __init__(self, content: _Optional[_Union[_content_pb2.Content, _Mapping]] = ..., embeds: _Optional[_Iterable[_Union[Message.Embed, _Mapping]]] = ...) -> None: ...
