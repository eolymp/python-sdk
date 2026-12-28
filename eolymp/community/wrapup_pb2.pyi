import datetime

from eolymp.atlas import submission_pb2 as _submission_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Wrapup(_message.Message):
    __slots__ = ("member_id", "year", "timezone", "submissions", "solved", "daily_solved", "hourly_submissions", "standing", "first_problem", "hard_won", "unsolved", "facts", "rounds", "topics", "languages", "awards")
    class Medal(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN_MEDAL: _ClassVar[Wrapup.Medal]
        GOLD_MEDAL: _ClassVar[Wrapup.Medal]
        SILVER_MEDAL: _ClassVar[Wrapup.Medal]
        BRONZE_MEDAL: _ClassVar[Wrapup.Medal]
    UNKNOWN_MEDAL: Wrapup.Medal
    GOLD_MEDAL: Wrapup.Medal
    SILVER_MEDAL: Wrapup.Medal
    BRONZE_MEDAL: Wrapup.Medal
    class FirstProblem(_message.Message):
        __slots__ = ("problem_id", "runtime", "solved_at")
        PROBLEM_ID_FIELD_NUMBER: _ClassVar[int]
        RUNTIME_FIELD_NUMBER: _ClassVar[int]
        SOLVED_AT_FIELD_NUMBER: _ClassVar[int]
        problem_id: str
        runtime: str
        solved_at: _timestamp_pb2.Timestamp
        def __init__(self, problem_id: _Optional[str] = ..., runtime: _Optional[str] = ..., solved_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...
    class HardWon(_message.Message):
        __slots__ = ("problem_id", "verdicts", "attempted_at", "solved_at")
        PROBLEM_ID_FIELD_NUMBER: _ClassVar[int]
        VERDICTS_FIELD_NUMBER: _ClassVar[int]
        ATTEMPTED_AT_FIELD_NUMBER: _ClassVar[int]
        SOLVED_AT_FIELD_NUMBER: _ClassVar[int]
        problem_id: str
        verdicts: _containers.RepeatedScalarFieldContainer[_submission_pb2.Submission.Verdict]
        attempted_at: _timestamp_pb2.Timestamp
        solved_at: _timestamp_pb2.Timestamp
        def __init__(self, problem_id: _Optional[str] = ..., verdicts: _Optional[_Iterable[_Union[_submission_pb2.Submission.Verdict, str]]] = ..., attempted_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., solved_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...
    class Unsolved(_message.Message):
        __slots__ = ("problem_id", "attempts", "attempted_at")
        PROBLEM_ID_FIELD_NUMBER: _ClassVar[int]
        ATTEMPTS_FIELD_NUMBER: _ClassVar[int]
        ATTEMPTED_AT_FIELD_NUMBER: _ClassVar[int]
        problem_id: str
        attempts: int
        attempted_at: _timestamp_pb2.Timestamp
        def __init__(self, problem_id: _Optional[str] = ..., attempts: _Optional[int] = ..., attempted_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...
    class Standing(_message.Message):
        __slots__ = ("metric", "top_percent", "value", "topic_id")
        class Metric(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
            __slots__ = ()
            UNKNOWN_METRIC: _ClassVar[Wrapup.Standing.Metric]
            SOLVED: _ClassVar[Wrapup.Standing.Metric]
            ACTIVE_DAYS: _ClassVar[Wrapup.Standing.Metric]
            HARD_PROBLEMS: _ClassVar[Wrapup.Standing.Metric]
            TOPIC: _ClassVar[Wrapup.Standing.Metric]
            CONTESTS: _ClassVar[Wrapup.Standing.Metric]
        UNKNOWN_METRIC: Wrapup.Standing.Metric
        SOLVED: Wrapup.Standing.Metric
        ACTIVE_DAYS: Wrapup.Standing.Metric
        HARD_PROBLEMS: Wrapup.Standing.Metric
        TOPIC: Wrapup.Standing.Metric
        CONTESTS: Wrapup.Standing.Metric
        METRIC_FIELD_NUMBER: _ClassVar[int]
        TOP_PERCENT_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        TOPIC_ID_FIELD_NUMBER: _ClassVar[int]
        metric: Wrapup.Standing.Metric
        top_percent: int
        value: int
        topic_id: str
        def __init__(self, metric: _Optional[_Union[Wrapup.Standing.Metric, str]] = ..., top_percent: _Optional[int] = ..., value: _Optional[int] = ..., topic_id: _Optional[str] = ...) -> None: ...
    class Fact(_message.Message):
        __slots__ = ("medals", "hard_problem", "rare_problem", "comeback", "streak")
        class Medals(_message.Message):
            __slots__ = ("medals", "contest_id", "rank", "participants")
            MEDALS_FIELD_NUMBER: _ClassVar[int]
            CONTEST_ID_FIELD_NUMBER: _ClassVar[int]
            RANK_FIELD_NUMBER: _ClassVar[int]
            PARTICIPANTS_FIELD_NUMBER: _ClassVar[int]
            medals: _containers.RepeatedScalarFieldContainer[Wrapup.Medal]
            contest_id: str
            rank: int
            participants: int
            def __init__(self, medals: _Optional[_Iterable[_Union[Wrapup.Medal, str]]] = ..., contest_id: _Optional[str] = ..., rank: _Optional[int] = ..., participants: _Optional[int] = ...) -> None: ...
        class HardProblem(_message.Message):
            __slots__ = ("problem_id",)
            PROBLEM_ID_FIELD_NUMBER: _ClassVar[int]
            problem_id: str
            def __init__(self, problem_id: _Optional[str] = ...) -> None: ...
        class RareProblem(_message.Message):
            __slots__ = ("problem_id", "solvers")
            PROBLEM_ID_FIELD_NUMBER: _ClassVar[int]
            SOLVERS_FIELD_NUMBER: _ClassVar[int]
            problem_id: str
            solvers: int
            def __init__(self, problem_id: _Optional[str] = ..., solvers: _Optional[int] = ...) -> None: ...
        class Comeback(_message.Message):
            __slots__ = ("problem_id", "attempted_at", "solved_at")
            PROBLEM_ID_FIELD_NUMBER: _ClassVar[int]
            ATTEMPTED_AT_FIELD_NUMBER: _ClassVar[int]
            SOLVED_AT_FIELD_NUMBER: _ClassVar[int]
            problem_id: str
            attempted_at: _timestamp_pb2.Timestamp
            solved_at: _timestamp_pb2.Timestamp
            def __init__(self, problem_id: _Optional[str] = ..., attempted_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., solved_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...
        class Streak(_message.Message):
            __slots__ = ("days",)
            DAYS_FIELD_NUMBER: _ClassVar[int]
            days: int
            def __init__(self, days: _Optional[int] = ...) -> None: ...
        MEDALS_FIELD_NUMBER: _ClassVar[int]
        HARD_PROBLEM_FIELD_NUMBER: _ClassVar[int]
        RARE_PROBLEM_FIELD_NUMBER: _ClassVar[int]
        COMEBACK_FIELD_NUMBER: _ClassVar[int]
        STREAK_FIELD_NUMBER: _ClassVar[int]
        medals: Wrapup.Fact.Medals
        hard_problem: Wrapup.Fact.HardProblem
        rare_problem: Wrapup.Fact.RareProblem
        comeback: Wrapup.Fact.Comeback
        streak: Wrapup.Fact.Streak
        def __init__(self, medals: _Optional[_Union[Wrapup.Fact.Medals, _Mapping]] = ..., hard_problem: _Optional[_Union[Wrapup.Fact.HardProblem, _Mapping]] = ..., rare_problem: _Optional[_Union[Wrapup.Fact.RareProblem, _Mapping]] = ..., comeback: _Optional[_Union[Wrapup.Fact.Comeback, _Mapping]] = ..., streak: _Optional[_Union[Wrapup.Fact.Streak, _Mapping]] = ...) -> None: ...
    class Round(_message.Message):
        __slots__ = ("contest_id", "rated_at", "rating", "rating_diff", "medal")
        CONTEST_ID_FIELD_NUMBER: _ClassVar[int]
        RATED_AT_FIELD_NUMBER: _ClassVar[int]
        RATING_FIELD_NUMBER: _ClassVar[int]
        RATING_DIFF_FIELD_NUMBER: _ClassVar[int]
        MEDAL_FIELD_NUMBER: _ClassVar[int]
        contest_id: str
        rated_at: _timestamp_pb2.Timestamp
        rating: int
        rating_diff: int
        medal: Wrapup.Medal
        def __init__(self, contest_id: _Optional[str] = ..., rated_at: _Optional[_Union[datetime.datetime, _timestamp_pb2.Timestamp, _Mapping]] = ..., rating: _Optional[int] = ..., rating_diff: _Optional[int] = ..., medal: _Optional[_Union[Wrapup.Medal, str]] = ...) -> None: ...
    class Topic(_message.Message):
        __slots__ = ("topic_id", "solved")
        TOPIC_ID_FIELD_NUMBER: _ClassVar[int]
        SOLVED_FIELD_NUMBER: _ClassVar[int]
        topic_id: str
        solved: int
        def __init__(self, topic_id: _Optional[str] = ..., solved: _Optional[int] = ...) -> None: ...
    class Language(_message.Message):
        __slots__ = ("language", "submissions")
        LANGUAGE_FIELD_NUMBER: _ClassVar[int]
        SUBMISSIONS_FIELD_NUMBER: _ClassVar[int]
        language: str
        submissions: int
        def __init__(self, language: _Optional[str] = ..., submissions: _Optional[int] = ...) -> None: ...
    class Award(_message.Message):
        __slots__ = ("achievement_id", "quantity", "holders")
        ACHIEVEMENT_ID_FIELD_NUMBER: _ClassVar[int]
        QUANTITY_FIELD_NUMBER: _ClassVar[int]
        HOLDERS_FIELD_NUMBER: _ClassVar[int]
        achievement_id: str
        quantity: int
        holders: int
        def __init__(self, achievement_id: _Optional[str] = ..., quantity: _Optional[int] = ..., holders: _Optional[int] = ...) -> None: ...
    MEMBER_ID_FIELD_NUMBER: _ClassVar[int]
    YEAR_FIELD_NUMBER: _ClassVar[int]
    TIMEZONE_FIELD_NUMBER: _ClassVar[int]
    SUBMISSIONS_FIELD_NUMBER: _ClassVar[int]
    SOLVED_FIELD_NUMBER: _ClassVar[int]
    DAILY_SOLVED_FIELD_NUMBER: _ClassVar[int]
    HOURLY_SUBMISSIONS_FIELD_NUMBER: _ClassVar[int]
    STANDING_FIELD_NUMBER: _ClassVar[int]
    FIRST_PROBLEM_FIELD_NUMBER: _ClassVar[int]
    HARD_WON_FIELD_NUMBER: _ClassVar[int]
    UNSOLVED_FIELD_NUMBER: _ClassVar[int]
    FACTS_FIELD_NUMBER: _ClassVar[int]
    ROUNDS_FIELD_NUMBER: _ClassVar[int]
    TOPICS_FIELD_NUMBER: _ClassVar[int]
    LANGUAGES_FIELD_NUMBER: _ClassVar[int]
    AWARDS_FIELD_NUMBER: _ClassVar[int]
    member_id: str
    year: int
    timezone: str
    submissions: int
    solved: int
    daily_solved: _containers.RepeatedScalarFieldContainer[int]
    hourly_submissions: _containers.RepeatedScalarFieldContainer[int]
    standing: Wrapup.Standing
    first_problem: Wrapup.FirstProblem
    hard_won: Wrapup.HardWon
    unsolved: Wrapup.Unsolved
    facts: _containers.RepeatedCompositeFieldContainer[Wrapup.Fact]
    rounds: _containers.RepeatedCompositeFieldContainer[Wrapup.Round]
    topics: _containers.RepeatedCompositeFieldContainer[Wrapup.Topic]
    languages: _containers.RepeatedCompositeFieldContainer[Wrapup.Language]
    awards: _containers.RepeatedCompositeFieldContainer[Wrapup.Award]
    def __init__(self, member_id: _Optional[str] = ..., year: _Optional[int] = ..., timezone: _Optional[str] = ..., submissions: _Optional[int] = ..., solved: _Optional[int] = ..., daily_solved: _Optional[_Iterable[int]] = ..., hourly_submissions: _Optional[_Iterable[int]] = ..., standing: _Optional[_Union[Wrapup.Standing, _Mapping]] = ..., first_problem: _Optional[_Union[Wrapup.FirstProblem, _Mapping]] = ..., hard_won: _Optional[_Union[Wrapup.HardWon, _Mapping]] = ..., unsolved: _Optional[_Union[Wrapup.Unsolved, _Mapping]] = ..., facts: _Optional[_Iterable[_Union[Wrapup.Fact, _Mapping]]] = ..., rounds: _Optional[_Iterable[_Union[Wrapup.Round, _Mapping]]] = ..., topics: _Optional[_Iterable[_Union[Wrapup.Topic, _Mapping]]] = ..., languages: _Optional[_Iterable[_Union[Wrapup.Language, _Mapping]]] = ..., awards: _Optional[_Iterable[_Union[Wrapup.Award, _Mapping]]] = ...) -> None: ...
