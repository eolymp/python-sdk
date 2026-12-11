import datetime

from eolymp.annotations import mcp_pb2 as _mcp_pb2
from eolymp.runtime import runtime_pb2 as _runtime_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Contest(_message.Message):
    __slots__ = ("id", "url", "resource_link", "space_link", "console_link", "name", "image_url", "created_at", "starts_at", "ends_at", "duration", "status", "visibility", "participation_mode", "join_unofficially", "require_admission", "allow_pause", "allow_finish_early", "allow_upsolve", "allow_followup", "display_editorials", "slug", "hide_jury_identity", "participant_type", "min_team_size", "max_team_size", "format", "key", "problem_count", "problem_count_hidden", "participant_count", "participant_count_hidden", "difficulty_rating", "difficulty_rating_estimated", "featured_until", "printer_id", "enable_reminder_notification", "reminder_notification_status", "enable_result_notification", "result_notification_status", "classification", "scoreboard_config", "environment_config", "certification_config", "rating_config", "proctoring_config", "staff")
    class Status(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        STATUS_UNKNOWN: _ClassVar[Contest.Status]
        SCHEDULED: _ClassVar[Contest.Status]
        OPEN: _ClassVar[Contest.Status]
        COMPLETE: _ClassVar[Contest.Status]
        SUSPENDED: _ClassVar[Contest.Status]
        FROZEN: _ClassVar[Contest.Status]
        FINALIZED: _ClassVar[Contest.Status]
    STATUS_UNKNOWN: Contest.Status
    SCHEDULED: Contest.Status
    OPEN: Contest.Status
    COMPLETE: Contest.Status
    SUSPENDED: Contest.Status
    FROZEN: Contest.Status
    FINALIZED: Contest.Status
    class Visibility(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        VISIBILITY_UNKNOWN: _ClassVar[Contest.Visibility]
        PUBLIC: _ClassVar[Contest.Visibility]
        UNLISTED: _ClassVar[Contest.Visibility]
        PRIVATE: _ClassVar[Contest.Visibility]
    VISIBILITY_UNKNOWN: Contest.Visibility
    PUBLIC: Contest.Visibility
    UNLISTED: Contest.Visibility
    PRIVATE: Contest.Visibility
    class ParticipationMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        PARTICIPATION_MODE_UNKNOWN: _ClassVar[Contest.ParticipationMode]
        ONLINE: _ClassVar[Contest.ParticipationMode]
        VIRTUAL: _ClassVar[Contest.ParticipationMode]
    PARTICIPATION_MODE_UNKNOWN: Contest.ParticipationMode
    ONLINE: Contest.ParticipationMode
    VIRTUAL: Contest.ParticipationMode
    class NotificationStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        NOTIFICATION_STATUS_UNKNOWN: _ClassVar[Contest.NotificationStatus]
        PENDING: _ClassVar[Contest.NotificationStatus]
        SENT: _ClassVar[Contest.NotificationStatus]
        DISABLED: _ClassVar[Contest.NotificationStatus]
    NOTIFICATION_STATUS_UNKNOWN: Contest.NotificationStatus
    PENDING: Contest.NotificationStatus
    SENT: Contest.NotificationStatus
    DISABLED: Contest.NotificationStatus
    class ParticipantType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN_PARTICIPANT_TYPE: _ClassVar[Contest.ParticipantType]
        INDIVIDUAL: _ClassVar[Contest.ParticipantType]
        TEAM: _ClassVar[Contest.ParticipantType]
    UNKNOWN_PARTICIPANT_TYPE: Contest.ParticipantType
    INDIVIDUAL: Contest.ParticipantType
    TEAM: Contest.ParticipantType
    class Format(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        FORMAT_UNKNOWN: _ClassVar[Contest.Format]
        IOI: _ClassVar[Contest.Format]
        ICPC: _ClassVar[Contest.Format]
    FORMAT_UNKNOWN: Contest.Format
    IOI: Contest.Format
    ICPC: Contest.Format
    class Patch(_message.Message):
        __slots__ = ("name", "image_url", "starts_at", "duration", "enable_reminder_notification", "ends_at", "enable_result_notification", "visibility", "join_unofficially", "require_admission", "allow_pause", "allow_finish_early", "allow_upsolve", "allow_followup", "key", "display_editorials", "slug", "hide_jury_identity", "participant_type", "min_team_size", "max_team_size", "featured_until", "printer_id", "scoreboard_config", "classification", "environment_config", "certification_config", "rating_config", "proctoring_config")
        NAME_FIELD_NUMBER: _ClassVar[int]
        IMAGE_URL_FIELD_NUMBER: _ClassVar[int]
        STARTS_AT_FIELD_NUMBER: _ClassVar[int]
        DURATION_FIELD_NUMBER: _ClassVar[int]
        ENABLE_REMINDER_NOTIFICATION_FIELD_NUMBER: _ClassVar[int]
        ENDS_AT_FIELD_NUMBER: _ClassVar[int]
        ENABLE_RESULT_NOTIFICATION_FIELD_NUMBER: _ClassVar[int]
        VISIBILITY_FIELD_NUMBER: _ClassVar[int]
        JOIN_UNOFFICIALLY_FIELD_NUMBER: _ClassVar[int]
        REQUIRE_ADMISSION_FIELD_NUMBER: _ClassVar[int]
        ALLOW_PAUSE_FIELD_NUMBER: _ClassVar[int]
        ALLOW_FINISH_EARLY_FIELD_NUMBER: _ClassVar[int]
        ALLOW_UPSOLVE_FIELD_NUMBER: _ClassVar[int]
        ALLOW_FOLLOWUP_FIELD_NUMBER: _ClassVar[int]
        KEY_FIELD_NUMBER: _ClassVar[int]
        DISPLAY_EDITORIALS_FIELD_NUMBER: _ClassVar[int]
        SLUG_FIELD_NUMBER: _ClassVar[int]
        HIDE_JURY_IDENTITY_FIELD_NUMBER: _ClassVar[int]
        PARTICIPANT_TYPE_FIELD_NUMBER: _ClassVar[int]
        MIN_TEAM_SIZE_FIELD_NUMBER: _ClassVar[int]
        MAX_TEAM_SIZE_FIELD_NUMBER: _ClassVar[int]
        FEATURED_UNTIL_FIELD_NUMBER: _ClassVar[int]
        PRINTER_ID_FIELD_NUMBER: _ClassVar[int]
        SCOREBOARD_CONFIG_FIELD_NUMBER: _ClassVar[int]
        CLASSIFICATION_FIELD_NUMBER: _ClassVar[int]
        ENVIRONMENT_CONFIG_FIELD_NUMBER: _ClassVar[int]
        CERTIFICATION_CONFIG_FIELD_NUMBER: _ClassVar[int]
        RATING_CONFIG_FIELD_NUMBER: _ClassVar[int]
        PROCTORING_CONFIG_FIELD_NUMBER: _ClassVar[int]
        name: str
        image_url: str
        starts_at: _timestamp_pb2.Timestamp
        duration: int
        enable_reminder_notification: bool
        ends_at: _timestamp_pb2.Timestamp
        enable_result_notification: bool
        visibility: Contest.Visibility
        join_unofficially: bool
        require_admission: bool
        allow_pause: bool
        allow_finish_early: bool
        allow_upsolve: bool
        allow_followup: bool
        key: str
        display_editorials: bool
        slug: str
        hide_jury_identity: bool
        participant_type: Contest.ParticipantType
        min_team_size: int
        max_team_size: int
        featured_until: _timestamp_pb2.Timestamp
        printer_id: str
        scoreboard_config: Contest.ScoreboardConfig
        classification: Contest.Classification
        environment_config: Contest.EnvironmentConfig
        certification_config: Contest.CertificationConfig
        rating_config: Contest.RatingConfig
        proctoring_config: Contest.ProctoringConfig
        def __init__(self, name: _Optional[str] = ..., image_url: _Optional[str] = ..., starts_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., duration: _Optional[int] = ..., enable_reminder_notification: _Optional[bool] = ..., ends_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., enable_result_notification: _Optional[bool] = ..., visibility: _Optional[_Union[Contest.Visibility, str]] = ..., join_unofficially: _Optional[bool] = ..., require_admission: _Optional[bool] = ..., allow_pause: _Optional[bool] = ..., allow_finish_early: _Optional[bool] = ..., allow_upsolve: _Optional[bool] = ..., allow_followup: _Optional[bool] = ..., key: _Optional[str] = ..., display_editorials: _Optional[bool] = ..., slug: _Optional[str] = ..., hide_jury_identity: _Optional[bool] = ..., participant_type: _Optional[_Union[Contest.ParticipantType, str]] = ..., min_team_size: _Optional[int] = ..., max_team_size: _Optional[int] = ..., featured_until: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., printer_id: _Optional[str] = ..., scoreboard_config: _Optional[_Union[Contest.ScoreboardConfig, _Mapping]] = ..., classification: _Optional[_Union[Contest.Classification, _Mapping]] = ..., environment_config: _Optional[_Union[Contest.EnvironmentConfig, _Mapping]] = ..., certification_config: _Optional[_Union[Contest.CertificationConfig, _Mapping]] = ..., rating_config: _Optional[_Union[Contest.RatingConfig, _Mapping]] = ..., proctoring_config: _Optional[_Union[Contest.ProctoringConfig, _Mapping]] = ...) -> None: ...
    class Extra(_message.Message):
        __slots__ = ()
        class Field(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            UNKNOWN: _ClassVar[Contest.Extra.Field]
            STAFF: _ClassVar[Contest.Extra.Field]
            CLASSIFICATION: _ClassVar[Contest.Extra.Field]
            SCOREBOARD_CONFIG: _ClassVar[Contest.Extra.Field]
            CERTIFICATION_CONFIG: _ClassVar[Contest.Extra.Field]
            ENVIRONMENT_CONFIG: _ClassVar[Contest.Extra.Field]
            RATING_CONFIG: _ClassVar[Contest.Extra.Field]
            PROCTORING_CONFIG: _ClassVar[Contest.Extra.Field]
        UNKNOWN: Contest.Extra.Field
        STAFF: Contest.Extra.Field
        CLASSIFICATION: Contest.Extra.Field
        SCOREBOARD_CONFIG: Contest.Extra.Field
        CERTIFICATION_CONFIG: Contest.Extra.Field
        ENVIRONMENT_CONFIG: Contest.Extra.Field
        RATING_CONFIG: Contest.Extra.Field
        PROCTORING_CONFIG: Contest.Extra.Field
        def __init__(self) -> None: ...
    class Classification(_message.Message):
        __slots__ = ("year", "series", "scale", "difficulty", "country", "region", "city")
        class Scale(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            UNKNOWN_SCALE: _ClassVar[Contest.Classification.Scale]
            LOCAL: _ClassVar[Contest.Classification.Scale]
            REGIONAL: _ClassVar[Contest.Classification.Scale]
            NATIONAL: _ClassVar[Contest.Classification.Scale]
            INTERNATIONAL: _ClassVar[Contest.Classification.Scale]
        UNKNOWN_SCALE: Contest.Classification.Scale
        LOCAL: Contest.Classification.Scale
        REGIONAL: Contest.Classification.Scale
        NATIONAL: Contest.Classification.Scale
        INTERNATIONAL: Contest.Classification.Scale
        YEAR_FIELD_NUMBER: _ClassVar[int]
        SERIES_FIELD_NUMBER: _ClassVar[int]
        SCALE_FIELD_NUMBER: _ClassVar[int]
        DIFFICULTY_FIELD_NUMBER: _ClassVar[int]
        COUNTRY_FIELD_NUMBER: _ClassVar[int]
        REGION_FIELD_NUMBER: _ClassVar[int]
        CITY_FIELD_NUMBER: _ClassVar[int]
        year: int
        series: str
        scale: Contest.Classification.Scale
        difficulty: int
        country: str
        region: str
        city: str
        def __init__(self, year: _Optional[int] = ..., series: _Optional[str] = ..., scale: _Optional[_Union[Contest.Classification.Scale, str]] = ..., difficulty: _Optional[int] = ..., country: _Optional[str] = ..., region: _Optional[str] = ..., city: _Optional[str] = ...) -> None: ...
    class ScoreboardConfig(_message.Message):
        __slots__ = ("visibility", "freezing_time", "unfreeze_delay", "attempt_penalty", "tie_breaker", "no_spoiler_ui", "share_key", "hide_disqualified")
        class Visibility(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            UNKNOWN_VISIBILITY: _ClassVar[Contest.ScoreboardConfig.Visibility]
            INVISIBLE: _ClassVar[Contest.ScoreboardConfig.Visibility]
            INTERNAL: _ClassVar[Contest.ScoreboardConfig.Visibility]
            PUBLIC: _ClassVar[Contest.ScoreboardConfig.Visibility]
        UNKNOWN_VISIBILITY: Contest.ScoreboardConfig.Visibility
        INVISIBLE: Contest.ScoreboardConfig.Visibility
        INTERNAL: Contest.ScoreboardConfig.Visibility
        PUBLIC: Contest.ScoreboardConfig.Visibility
        VISIBILITY_FIELD_NUMBER: _ClassVar[int]
        FREEZING_TIME_FIELD_NUMBER: _ClassVar[int]
        UNFREEZE_DELAY_FIELD_NUMBER: _ClassVar[int]
        ATTEMPT_PENALTY_FIELD_NUMBER: _ClassVar[int]
        TIE_BREAKER_FIELD_NUMBER: _ClassVar[int]
        NO_SPOILER_UI_FIELD_NUMBER: _ClassVar[int]
        SHARE_KEY_FIELD_NUMBER: _ClassVar[int]
        HIDE_DISQUALIFIED_FIELD_NUMBER: _ClassVar[int]
        visibility: Contest.ScoreboardConfig.Visibility
        freezing_time: int
        unfreeze_delay: int
        attempt_penalty: int
        tie_breaker: str
        no_spoiler_ui: bool
        share_key: str
        hide_disqualified: bool
        def __init__(self, visibility: _Optional[_Union[Contest.ScoreboardConfig.Visibility, str]] = ..., freezing_time: _Optional[int] = ..., unfreeze_delay: _Optional[int] = ..., attempt_penalty: _Optional[int] = ..., tie_breaker: _Optional[str] = ..., no_spoiler_ui: _Optional[bool] = ..., share_key: _Optional[str] = ..., hide_disqualified: _Optional[bool] = ...) -> None: ...
    class RatingConfig(_message.Message):
        __slots__ = ("rated", "max_rating")
        RATED_FIELD_NUMBER: _ClassVar[int]
        MAX_RATING_FIELD_NUMBER: _ClassVar[int]
        rated: bool
        max_rating: int
        def __init__(self, rated: _Optional[bool] = ..., max_rating: _Optional[int] = ...) -> None: ...
    class CertificationConfig(_message.Message):
        __slots__ = ("enabled", "affiliation", "signers")
        class Signer(_message.Message):
            __slots__ = ("name", "title")
            NAME_FIELD_NUMBER: _ClassVar[int]
            TITLE_FIELD_NUMBER: _ClassVar[int]
            name: str
            title: str
            def __init__(self, name: _Optional[str] = ..., title: _Optional[str] = ...) -> None: ...
        ENABLED_FIELD_NUMBER: _ClassVar[int]
        AFFILIATION_FIELD_NUMBER: _ClassVar[int]
        SIGNERS_FIELD_NUMBER: _ClassVar[int]
        enabled: bool
        affiliation: str
        signers: _containers.RepeatedCompositeFieldContainer[Contest.CertificationConfig.Signer]
        def __init__(self, enabled: _Optional[bool] = ..., affiliation: _Optional[str] = ..., signers: _Optional[_Iterable[_Union[Contest.CertificationConfig.Signer, _Mapping]]] = ...) -> None: ...
    class ProctoringConfig(_message.Message):
        __slots__ = ("mode", "upload_tolerance")
        class Mode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            UNKNOWN_MODE: _ClassVar[Contest.ProctoringConfig.Mode]
            NONE: _ClassVar[Contest.ProctoringConfig.Mode]
            SCREEN: _ClassVar[Contest.ProctoringConfig.Mode]
            SCREEN_AND_CAMERA: _ClassVar[Contest.ProctoringConfig.Mode]
            SCREEN_AND_TWO_CAMERAS: _ClassVar[Contest.ProctoringConfig.Mode]
        UNKNOWN_MODE: Contest.ProctoringConfig.Mode
        NONE: Contest.ProctoringConfig.Mode
        SCREEN: Contest.ProctoringConfig.Mode
        SCREEN_AND_CAMERA: Contest.ProctoringConfig.Mode
        SCREEN_AND_TWO_CAMERAS: Contest.ProctoringConfig.Mode
        MODE_FIELD_NUMBER: _ClassVar[int]
        UPLOAD_TOLERANCE_FIELD_NUMBER: _ClassVar[int]
        mode: Contest.ProctoringConfig.Mode
        upload_tolerance: int
        def __init__(self, mode: _Optional[_Union[Contest.ProctoringConfig.Mode, str]] = ..., upload_tolerance: _Optional[int] = ...) -> None: ...
    class EnvironmentConfig(_message.Message):
        __slots__ = ("runtimes",)
        RUNTIMES_FIELD_NUMBER: _ClassVar[int]
        runtimes: _containers.RepeatedCompositeFieldContainer[_runtime_pb2.Runtime]
        def __init__(self, runtimes: _Optional[_Iterable[_Union[_runtime_pb2.Runtime, _Mapping]]] = ...) -> None: ...
    class Staff(_message.Message):
        __slots__ = ("member_id", "display_name", "role")
        MEMBER_ID_FIELD_NUMBER: _ClassVar[int]
        DISPLAY_NAME_FIELD_NUMBER: _ClassVar[int]
        ROLE_FIELD_NUMBER: _ClassVar[int]
        member_id: str
        display_name: str
        role: str
        def __init__(self, member_id: _Optional[str] = ..., display_name: _Optional[str] = ..., role: _Optional[str] = ...) -> None: ...
    ID_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_LINK_FIELD_NUMBER: _ClassVar[int]
    SPACE_LINK_FIELD_NUMBER: _ClassVar[int]
    CONSOLE_LINK_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    IMAGE_URL_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    STARTS_AT_FIELD_NUMBER: _ClassVar[int]
    ENDS_AT_FIELD_NUMBER: _ClassVar[int]
    DURATION_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    VISIBILITY_FIELD_NUMBER: _ClassVar[int]
    PARTICIPATION_MODE_FIELD_NUMBER: _ClassVar[int]
    JOIN_UNOFFICIALLY_FIELD_NUMBER: _ClassVar[int]
    REQUIRE_ADMISSION_FIELD_NUMBER: _ClassVar[int]
    ALLOW_PAUSE_FIELD_NUMBER: _ClassVar[int]
    ALLOW_FINISH_EARLY_FIELD_NUMBER: _ClassVar[int]
    ALLOW_UPSOLVE_FIELD_NUMBER: _ClassVar[int]
    ALLOW_FOLLOWUP_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_EDITORIALS_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    HIDE_JURY_IDENTITY_FIELD_NUMBER: _ClassVar[int]
    PARTICIPANT_TYPE_FIELD_NUMBER: _ClassVar[int]
    MIN_TEAM_SIZE_FIELD_NUMBER: _ClassVar[int]
    MAX_TEAM_SIZE_FIELD_NUMBER: _ClassVar[int]
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    KEY_FIELD_NUMBER: _ClassVar[int]
    PROBLEM_COUNT_FIELD_NUMBER: _ClassVar[int]
    PROBLEM_COUNT_HIDDEN_FIELD_NUMBER: _ClassVar[int]
    PARTICIPANT_COUNT_FIELD_NUMBER: _ClassVar[int]
    PARTICIPANT_COUNT_HIDDEN_FIELD_NUMBER: _ClassVar[int]
    DIFFICULTY_RATING_FIELD_NUMBER: _ClassVar[int]
    DIFFICULTY_RATING_ESTIMATED_FIELD_NUMBER: _ClassVar[int]
    FEATURED_UNTIL_FIELD_NUMBER: _ClassVar[int]
    PRINTER_ID_FIELD_NUMBER: _ClassVar[int]
    ENABLE_REMINDER_NOTIFICATION_FIELD_NUMBER: _ClassVar[int]
    REMINDER_NOTIFICATION_STATUS_FIELD_NUMBER: _ClassVar[int]
    ENABLE_RESULT_NOTIFICATION_FIELD_NUMBER: _ClassVar[int]
    RESULT_NOTIFICATION_STATUS_FIELD_NUMBER: _ClassVar[int]
    CLASSIFICATION_FIELD_NUMBER: _ClassVar[int]
    SCOREBOARD_CONFIG_FIELD_NUMBER: _ClassVar[int]
    ENVIRONMENT_CONFIG_FIELD_NUMBER: _ClassVar[int]
    CERTIFICATION_CONFIG_FIELD_NUMBER: _ClassVar[int]
    RATING_CONFIG_FIELD_NUMBER: _ClassVar[int]
    PROCTORING_CONFIG_FIELD_NUMBER: _ClassVar[int]
    STAFF_FIELD_NUMBER: _ClassVar[int]
    id: str
    url: str
    resource_link: str
    space_link: str
    console_link: str
    name: str
    image_url: str
    created_at: _timestamp_pb2.Timestamp
    starts_at: _timestamp_pb2.Timestamp
    ends_at: _timestamp_pb2.Timestamp
    duration: int
    status: Contest.Status
    visibility: Contest.Visibility
    participation_mode: Contest.ParticipationMode
    join_unofficially: bool
    require_admission: bool
    allow_pause: bool
    allow_finish_early: bool
    allow_upsolve: bool
    allow_followup: bool
    display_editorials: bool
    slug: str
    hide_jury_identity: bool
    participant_type: Contest.ParticipantType
    min_team_size: int
    max_team_size: int
    format: Contest.Format
    key: str
    problem_count: int
    problem_count_hidden: bool
    participant_count: int
    participant_count_hidden: bool
    difficulty_rating: int
    difficulty_rating_estimated: bool
    featured_until: _timestamp_pb2.Timestamp
    printer_id: str
    enable_reminder_notification: bool
    reminder_notification_status: Contest.NotificationStatus
    enable_result_notification: bool
    result_notification_status: Contest.NotificationStatus
    classification: Contest.Classification
    scoreboard_config: Contest.ScoreboardConfig
    environment_config: Contest.EnvironmentConfig
    certification_config: Contest.CertificationConfig
    rating_config: Contest.RatingConfig
    proctoring_config: Contest.ProctoringConfig
    staff: _containers.RepeatedCompositeFieldContainer[Contest.Staff]
    def __init__(self, id: _Optional[str] = ..., url: _Optional[str] = ..., resource_link: _Optional[str] = ..., space_link: _Optional[str] = ..., console_link: _Optional[str] = ..., name: _Optional[str] = ..., image_url: _Optional[str] = ..., created_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., starts_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., ends_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., duration: _Optional[int] = ..., status: _Optional[_Union[Contest.Status, str]] = ..., visibility: _Optional[_Union[Contest.Visibility, str]] = ..., participation_mode: _Optional[_Union[Contest.ParticipationMode, str]] = ..., join_unofficially: _Optional[bool] = ..., require_admission: _Optional[bool] = ..., allow_pause: _Optional[bool] = ..., allow_finish_early: _Optional[bool] = ..., allow_upsolve: _Optional[bool] = ..., allow_followup: _Optional[bool] = ..., display_editorials: _Optional[bool] = ..., slug: _Optional[str] = ..., hide_jury_identity: _Optional[bool] = ..., participant_type: _Optional[_Union[Contest.ParticipantType, str]] = ..., min_team_size: _Optional[int] = ..., max_team_size: _Optional[int] = ..., format: _Optional[_Union[Contest.Format, str]] = ..., key: _Optional[str] = ..., problem_count: _Optional[int] = ..., problem_count_hidden: _Optional[bool] = ..., participant_count: _Optional[int] = ..., participant_count_hidden: _Optional[bool] = ..., difficulty_rating: _Optional[int] = ..., difficulty_rating_estimated: _Optional[bool] = ..., featured_until: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., printer_id: _Optional[str] = ..., enable_reminder_notification: _Optional[bool] = ..., reminder_notification_status: _Optional[_Union[Contest.NotificationStatus, str]] = ..., enable_result_notification: _Optional[bool] = ..., result_notification_status: _Optional[_Union[Contest.NotificationStatus, str]] = ..., classification: _Optional[_Union[Contest.Classification, _Mapping]] = ..., scoreboard_config: _Optional[_Union[Contest.ScoreboardConfig, _Mapping]] = ..., environment_config: _Optional[_Union[Contest.EnvironmentConfig, _Mapping]] = ..., certification_config: _Optional[_Union[Contest.CertificationConfig, _Mapping]] = ..., rating_config: _Optional[_Union[Contest.RatingConfig, _Mapping]] = ..., proctoring_config: _Optional[_Union[Contest.ProctoringConfig, _Mapping]] = ..., staff: _Optional[_Iterable[_Union[Contest.Staff, _Mapping]]] = ...) -> None: ...
