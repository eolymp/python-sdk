import datetime

from eolymp.annotations import mcp_pb2 as _mcp_pb2
from eolymp.universe import quota_pb2 as _quota_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Space(_message.Message):
    __slots__ = ("id", "url", "home_url", "issuer_url", "graphql_url", "resource_link", "space_link", "console_link", "graphql_link", "key", "name", "image", "visibility", "status", "features", "subscription", "affiliation", "discord_guild_id", "locales", "primary_color")
    class Status(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN_STATUS: _ClassVar[Space.Status]
        TRIAL: _ClassVar[Space.Status]
        ACTIVE: _ClassVar[Space.Status]
        SUSPENDED: _ClassVar[Space.Status]
    UNKNOWN_STATUS: Space.Status
    TRIAL: Space.Status
    ACTIVE: Space.Status
    SUSPENDED: Space.Status
    class Visibility(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN_VISIBILITY: _ClassVar[Space.Visibility]
        PUBLIC: _ClassVar[Space.Visibility]
        PRIVATE: _ClassVar[Space.Visibility]
    UNKNOWN_VISIBILITY: Space.Visibility
    PUBLIC: Space.Visibility
    PRIVATE: Space.Visibility
    class Feature(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN_FEATURE: _ClassVar[Space.Feature]
        PRINTERS: _ClassVar[Space.Feature]
        NEWSLETTERS: _ClassVar[Space.Feature]
        MEMBER_CREDITS: _ClassVar[Space.Feature]
        MERCHANDISE_STORE: _ClassVar[Space.Feature]
        RATING: _ClassVar[Space.Feature]
        TEMPLATE_GENERATOR: _ClassVar[Space.Feature]
        ACHIEVEMENTS: _ClassVar[Space.Feature]
        PROCTORING: _ClassVar[Space.Feature]
        BATTLES: _ClassVar[Space.Feature]
    UNKNOWN_FEATURE: Space.Feature
    PRINTERS: Space.Feature
    NEWSLETTERS: Space.Feature
    MEMBER_CREDITS: Space.Feature
    MERCHANDISE_STORE: Space.Feature
    RATING: Space.Feature
    TEMPLATE_GENERATOR: Space.Feature
    ACHIEVEMENTS: Space.Feature
    PROCTORING: Space.Feature
    BATTLES: Space.Feature
    class Extra(_message.Message):
        __slots__ = ()
        class Field(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            UNKNOWN_EXTRA: _ClassVar[Space.Extra.Field]
            SUBSCRIPTION: _ClassVar[Space.Extra.Field]
        UNKNOWN_EXTRA: Space.Extra.Field
        SUBSCRIPTION: Space.Extra.Field
        def __init__(self) -> None: ...
    class Patch(_message.Message):
        __slots__ = ("key", "name", "image", "visibility", "affiliation", "locales", "unset_locales", "primary_color")
        KEY_FIELD_NUMBER: _ClassVar[int]
        NAME_FIELD_NUMBER: _ClassVar[int]
        IMAGE_FIELD_NUMBER: _ClassVar[int]
        VISIBILITY_FIELD_NUMBER: _ClassVar[int]
        AFFILIATION_FIELD_NUMBER: _ClassVar[int]
        LOCALES_FIELD_NUMBER: _ClassVar[int]
        UNSET_LOCALES_FIELD_NUMBER: _ClassVar[int]
        PRIMARY_COLOR_FIELD_NUMBER: _ClassVar[int]
        key: str
        name: str
        image: str
        visibility: Space.Visibility
        affiliation: str
        locales: _containers.RepeatedScalarFieldContainer[str]
        unset_locales: bool
        primary_color: str
        def __init__(self, key: _Optional[str] = ..., name: _Optional[str] = ..., image: _Optional[str] = ..., visibility: _Optional[_Union[Space.Visibility, str]] = ..., affiliation: _Optional[str] = ..., locales: _Optional[_Iterable[str]] = ..., unset_locales: _Optional[bool] = ..., primary_color: _Optional[str] = ...) -> None: ...
    class Subscription(_message.Message):
        __slots__ = ("plan", "seats", "usage", "usage_based_billing", "quota", "billing_period_start", "billing_period_end", "quota_period_start", "quota_period_end")
        PLAN_FIELD_NUMBER: _ClassVar[int]
        SEATS_FIELD_NUMBER: _ClassVar[int]
        USAGE_FIELD_NUMBER: _ClassVar[int]
        USAGE_BASED_BILLING_FIELD_NUMBER: _ClassVar[int]
        QUOTA_FIELD_NUMBER: _ClassVar[int]
        BILLING_PERIOD_START_FIELD_NUMBER: _ClassVar[int]
        BILLING_PERIOD_END_FIELD_NUMBER: _ClassVar[int]
        QUOTA_PERIOD_START_FIELD_NUMBER: _ClassVar[int]
        QUOTA_PERIOD_END_FIELD_NUMBER: _ClassVar[int]
        plan: str
        seats: int
        usage: int
        usage_based_billing: bool
        quota: _quota_pb2.Quota
        billing_period_start: _timestamp_pb2.Timestamp
        billing_period_end: _timestamp_pb2.Timestamp
        quota_period_start: _timestamp_pb2.Timestamp
        quota_period_end: _timestamp_pb2.Timestamp
        def __init__(self, plan: _Optional[str] = ..., seats: _Optional[int] = ..., usage: _Optional[int] = ..., usage_based_billing: _Optional[bool] = ..., quota: _Optional[_Union[_quota_pb2.Quota, _Mapping]] = ..., billing_period_start: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., billing_period_end: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., quota_period_start: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., quota_period_end: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...
    ID_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    HOME_URL_FIELD_NUMBER: _ClassVar[int]
    ISSUER_URL_FIELD_NUMBER: _ClassVar[int]
    GRAPHQL_URL_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_LINK_FIELD_NUMBER: _ClassVar[int]
    SPACE_LINK_FIELD_NUMBER: _ClassVar[int]
    CONSOLE_LINK_FIELD_NUMBER: _ClassVar[int]
    GRAPHQL_LINK_FIELD_NUMBER: _ClassVar[int]
    KEY_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    VISIBILITY_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    FEATURES_FIELD_NUMBER: _ClassVar[int]
    SUBSCRIPTION_FIELD_NUMBER: _ClassVar[int]
    AFFILIATION_FIELD_NUMBER: _ClassVar[int]
    DISCORD_GUILD_ID_FIELD_NUMBER: _ClassVar[int]
    LOCALES_FIELD_NUMBER: _ClassVar[int]
    PRIMARY_COLOR_FIELD_NUMBER: _ClassVar[int]
    id: str
    url: str
    home_url: str
    issuer_url: str
    graphql_url: str
    resource_link: str
    space_link: str
    console_link: str
    graphql_link: str
    key: str
    name: str
    image: str
    visibility: Space.Visibility
    status: Space.Status
    features: _containers.RepeatedScalarFieldContainer[Space.Feature]
    subscription: Space.Subscription
    affiliation: str
    discord_guild_id: str
    locales: _containers.RepeatedScalarFieldContainer[str]
    primary_color: str
    def __init__(self, id: _Optional[str] = ..., url: _Optional[str] = ..., home_url: _Optional[str] = ..., issuer_url: _Optional[str] = ..., graphql_url: _Optional[str] = ..., resource_link: _Optional[str] = ..., space_link: _Optional[str] = ..., console_link: _Optional[str] = ..., graphql_link: _Optional[str] = ..., key: _Optional[str] = ..., name: _Optional[str] = ..., image: _Optional[str] = ..., visibility: _Optional[_Union[Space.Visibility, str]] = ..., status: _Optional[_Union[Space.Status, str]] = ..., features: _Optional[_Iterable[_Union[Space.Feature, str]]] = ..., subscription: _Optional[_Union[Space.Subscription, _Mapping]] = ..., affiliation: _Optional[str] = ..., discord_guild_id: _Optional[str] = ..., locales: _Optional[_Iterable[str]] = ..., primary_color: _Optional[str] = ...) -> None: ...
