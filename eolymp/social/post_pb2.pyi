import datetime

from eolymp.annotations import mcp_pb2 as _mcp_pb2
from eolymp.ecm import content_pb2 as _content_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Post(_message.Message):
    __slots__ = ("id", "title", "content", "channel_ids", "status", "publications", "reference", "created_at", "scheduled_at", "published_at")
    class Status(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN_STATUS: _ClassVar[Post.Status]
        DRAFT: _ClassVar[Post.Status]
        SCHEDULED: _ClassVar[Post.Status]
        PUBLISHED: _ClassVar[Post.Status]
    UNKNOWN_STATUS: Post.Status
    DRAFT: Post.Status
    SCHEDULED: Post.Status
    PUBLISHED: Post.Status
    class Extra(_message.Message):
        __slots__ = ()
        class Field(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            UNKNOWN_EXTRA: _ClassVar[Post.Extra.Field]
            CONTENT_VALUE: _ClassVar[Post.Extra.Field]
            CONTENT_RENDER: _ClassVar[Post.Extra.Field]
        UNKNOWN_EXTRA: Post.Extra.Field
        CONTENT_VALUE: Post.Extra.Field
        CONTENT_RENDER: Post.Extra.Field
        def __init__(self) -> None: ...
    class Publication(_message.Message):
        __slots__ = ("channel_id", "channel_name", "status", "error", "url", "synced_at", "kind")
        class Kind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            UNKNOWN_KIND: _ClassVar[Post.Publication.Kind]
            DISCORD: _ClassVar[Post.Publication.Kind]
            TELEGRAM: _ClassVar[Post.Publication.Kind]
        UNKNOWN_KIND: Post.Publication.Kind
        DISCORD: Post.Publication.Kind
        TELEGRAM: Post.Publication.Kind
        class Status(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            UNKNOWN_STATUS: _ClassVar[Post.Publication.Status]
            PENDING: _ClassVar[Post.Publication.Status]
            SYNCED: _ClassVar[Post.Publication.Status]
            FAILED: _ClassVar[Post.Publication.Status]
        UNKNOWN_STATUS: Post.Publication.Status
        PENDING: Post.Publication.Status
        SYNCED: Post.Publication.Status
        FAILED: Post.Publication.Status
        CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
        CHANNEL_NAME_FIELD_NUMBER: _ClassVar[int]
        STATUS_FIELD_NUMBER: _ClassVar[int]
        ERROR_FIELD_NUMBER: _ClassVar[int]
        URL_FIELD_NUMBER: _ClassVar[int]
        SYNCED_AT_FIELD_NUMBER: _ClassVar[int]
        KIND_FIELD_NUMBER: _ClassVar[int]
        channel_id: str
        channel_name: str
        status: Post.Publication.Status
        error: str
        url: str
        synced_at: _timestamp_pb2.Timestamp
        kind: Post.Publication.Kind
        def __init__(self, channel_id: _Optional[str] = ..., channel_name: _Optional[str] = ..., status: _Optional[_Union[Post.Publication.Status, str]] = ..., error: _Optional[str] = ..., url: _Optional[str] = ..., synced_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., kind: _Optional[_Union[Post.Publication.Kind, str]] = ...) -> None: ...
    class Patch(_message.Message):
        __slots__ = ("title", "content", "channel_ids", "unset_channel_ids", "reference")
        TITLE_FIELD_NUMBER: _ClassVar[int]
        CONTENT_FIELD_NUMBER: _ClassVar[int]
        CHANNEL_IDS_FIELD_NUMBER: _ClassVar[int]
        UNSET_CHANNEL_IDS_FIELD_NUMBER: _ClassVar[int]
        REFERENCE_FIELD_NUMBER: _ClassVar[int]
        title: str
        content: _content_pb2.Content
        channel_ids: _containers.RepeatedScalarFieldContainer[str]
        unset_channel_ids: bool
        reference: str
        def __init__(self, title: _Optional[str] = ..., content: _Optional[_Union[_content_pb2.Content, _Mapping]] = ..., channel_ids: _Optional[_Iterable[str]] = ..., unset_channel_ids: _Optional[bool] = ..., reference: _Optional[str] = ...) -> None: ...
    ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_IDS_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    PUBLICATIONS_FIELD_NUMBER: _ClassVar[int]
    REFERENCE_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    SCHEDULED_AT_FIELD_NUMBER: _ClassVar[int]
    PUBLISHED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    title: str
    content: _content_pb2.Content
    channel_ids: _containers.RepeatedScalarFieldContainer[str]
    status: Post.Status
    publications: _containers.RepeatedCompositeFieldContainer[Post.Publication]
    reference: str
    created_at: _timestamp_pb2.Timestamp
    scheduled_at: _timestamp_pb2.Timestamp
    published_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., title: _Optional[str] = ..., content: _Optional[_Union[_content_pb2.Content, _Mapping]] = ..., channel_ids: _Optional[_Iterable[str]] = ..., status: _Optional[_Union[Post.Status, str]] = ..., publications: _Optional[_Iterable[_Union[Post.Publication, _Mapping]]] = ..., reference: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., scheduled_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., published_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...
