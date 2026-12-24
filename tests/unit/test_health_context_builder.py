"""Unit tests for safe AI health context."""

from datetime import datetime
from unittest.mock import patch

import pytest

from core.health_context_builder import (
    _format_rounded_active_minutes,
    _format_rounded_sleep_hours,
    _format_rounded_steps,
    _round_sleep_hours,
    build_recent_health_patterns,
    build_safe_health_guidance_summary,
    format_health_guidance_for_user_reply,
)
from integrations.google_health.data_handlers import ensure_health_directory, save_health_signals


@pytest.mark.unit
@pytest.mark.integrations
def test_format_health_guidance_for_user_reply_strips_prompt_framing():
    summary = (
        "Health personalization (wellness-oriented, not medical): "
        "Recent rest and recovery patterns suggest a gentler day. "
        "Never diagnose, cite wearables, or suggest medical treatment."
    )
    text = format_health_guidance_for_user_reply(summary)
    assert "Health personalization" not in text
    assert "Never diagnose" not in text
    assert "gentler day" in text.lower()


@pytest.mark.unit
@pytest.mark.integrations
def test_wellness_counts_round_halves_away_from_zero():
    assert _round_sleep_hours(7.25) == 7.5
    assert _round_sleep_hours(7.75) == 8.0
    assert _format_rounded_sleep_hours(7.25) == "7.5 hours of sleep"
    assert _format_rounded_steps(50) == "100 steps"
    assert _format_rounded_steps(250) == "300 steps"
    assert _format_rounded_active_minutes(2.5) == "5 active minutes"
    assert _format_rounded_active_minutes(12.5) == "15 active minutes"
    assert _format_rounded_steps(40) == "under 100 steps"
    assert _format_rounded_steps(0) == "0 steps"
    assert _format_rounded_active_minutes(2) == "under 5 active minutes"
    assert _format_rounded_active_minutes(0) == "0 active minutes"
    assert _format_rounded_sleep_hours(0.2) == "under 30 minutes of sleep"
    assert _format_rounded_sleep_hours(0) == "0 hours of sleep"


@pytest.mark.unit
@pytest.mark.integrations
def test_small_positive_counts_are_not_called_about_zero():
    from core.health_context_builder import _health_signal_notes, _streak_reply_phrase

    notes = _health_signal_notes(
        {"steps": 40, "active_minutes": 2, "sleep_hours": 0.2},
        voice="you",
    )
    text = " ".join(phrase for _, phrase in notes)
    assert "under 100 steps" in text
    assert "under 5 active minutes" in text
    assert "under 30 minutes of sleep" in text
    assert "about 0" not in text
    assert "about under" not in text
    assert _streak_reply_phrase(
        "lighter activity for 2 days in a row", "under 100 steps"
    ) == "lighter activity for 2 days in a row (under 100 steps)"


@pytest.mark.unit
@pytest.mark.integrations
def test_quality_only_nights_are_a_lighter_sleep_streak(monkeypatch):
    from core.health_context_builder import _health_streaks

    signals = [
        {
            "date": "2026-06-26",
            "sleep_quality": "low",
            "sleep_recovery": "normal",
            "sleep_vs_baseline": "normal",
            "sleep_hours": 8.0,
        },
        {
            "date": "2026-06-27",
            "sleep_quality": "low",
            "sleep_recovery": "normal",
            "sleep_vs_baseline": "normal",
            "sleep_hours": 7.5,
        },
    ]
    monkeypatch.setattr(
        "core.health_context_builder.load_health_signals",
        lambda user_id: {"signals": signals},
    )
    streaks = _health_streaks("user", signals[-1])
    assert streaks == [("sleep", "lighter sleep for 2 days in a row", "")]


@pytest.mark.unit
@pytest.mark.integrations
def test_median_number_uses_the_middle_value():
    from core.health_context_builder import _median_number

    assert _median_number([4.0, 4.5, 7.0]) == 4.5
    assert _median_number([4.0, 5.0]) == 4.5
    assert _median_number([1800, 2000, 2200]) == 2000
    assert _median_number([True, float("nan"), None, 5]) == 5.0
    assert _median_number([]) is None


@pytest.mark.unit
@pytest.mark.integrations
def test_streak_median_uses_active_minutes_when_steps_are_missing(monkeypatch):
    from core.health_context_builder import _health_streaks

    signals = [
        {
            "date": "2026-06-26",
            "activity_level": "low",
            "active_intensity": "low",
            "active_minutes": 10,
        },
        {
            "date": "2026-06-27",
            "activity_level": "low",
            "active_intensity": "low",
            "active_minutes": 20,
        },
    ]
    monkeypatch.setattr(
        "core.health_context_builder.load_health_signals",
        lambda user_id: {"signals": signals},
    )

    streaks = _health_streaks("user", signals[-1])

    assert streaks == [
        ("movement", "lighter activity for 2 days in a row", "15 active minutes")
    ]


@pytest.mark.unit
@pytest.mark.integrations
@pytest.mark.user
def test_build_user_facing_signal_wellness_snippet_uses_coarse_fields(test_data_dir):
    from core import update_user_account
    from core.health_context_builder import build_user_facing_signal_wellness_snippet
    from integrations.google_health.data_handlers import ensure_health_directory, save_health_signals
    from tests.test_helpers.test_utilities.test_user_factory import TestUserFactory

    user_id = "health-coarse-snippet-user"
    TestUserFactory.create_basic_user(user_id, test_data_dir=test_data_dir)
    update_user_account(user_id, {"features": {"google_health": "enabled"}})
    ensure_health_directory(user_id)
    save_health_signals(
        user_id,
        {
            "schema_version": 2,
            "updated_at": "2026-07-12 20:58:03",
            "signals": [
                {
                    "date": "2026-07-11",
                    "steps": 2437,
                    "confidence": "medium",
                },
                {
                    "date": "2026-07-12",
                    "sleep_recovery": "high",
                    "sleep_hours": 7.2,
                    "steps": 2437,
                    "sleep_vs_baseline": "normal",
                    "sleep_quality": "high",
                    "activity_level": "low",
                    "active_intensity": "high",
                    "active_minutes_comparable": True,
                    "resting_hr_signal": "normal",
                    "hrv_signal": "low",
                    "confidence": "high",
                    "message_guidance": [],
                    "baseline_days_used": 28,
                    "computed_at": "2026-07-12 20:58:03",
                }
            ],
        },
    )

    fixed_now = datetime.strptime("2026-07-12 20:58:00", "%Y-%m-%d %H:%M:%S")
    with patch("core.health_signals.now_datetime_full", return_value=fixed_now):
        snippet = build_user_facing_signal_wellness_snippet(user_id)

    assert "solid night" not in snippet.lower()
    assert "about 7 hours of sleep" in snippet
    assert "about 2,400 steps" in snippet
    assert "~" not in snippet
    assert "gentler pace" in snippet.lower()
    assert "sleep quality" not in snippet.lower()
    assert "close to your usual amount" in snippet.lower()
    assert "7.2" not in snippet
    assert "2437" not in snippet


@pytest.mark.unit
@pytest.mark.user
def test_guidance_summary_omits_raw_metrics(test_data_dir):
    from core import update_user_account
    from tests.test_helpers.test_utilities.test_user_factory import TestUserFactory

    user_id = "health-context-user"
    TestUserFactory.create_basic_user(user_id, test_data_dir=test_data_dir)
    update_user_account(user_id, {"features": {"google_health": "enabled"}})
    ensure_health_directory(user_id)
    save_health_signals(
        user_id,
        {
            "schema_version": 2,
            "updated_at": "2026-06-27 12:00:00",
            "signals": [
                {
                    "date": "2026-06-27",
                    "sleep_recovery": "low",
                    "sleep_hours": 4.8,
                    "steps": 2437,
                    "sleep_vs_baseline": "below",
                    "activity_level": "low",
                    "resting_hr_signal": "elevated",
                    "hrv_signal": "low",
                    "confidence": "medium",
                    "message_guidance": ["use_gentle_tone", "keep_expectations_small"],
                    "baseline_days_used": 10,
                    "computed_at": "2026-06-27 12:00:00",
                }
            ],
        },
    )

    fixed_now = datetime.strptime("2026-06-27 08:00:00", "%Y-%m-%d %H:%M:%S")
    with patch("core.health_signals.now_datetime_full", return_value=fixed_now):
        summary = build_safe_health_guidance_summary(user_id)

    assert summary
    assert "4.8" not in summary
    assert "480" not in summary
    assert "2437" not in summary
    assert "~2,400" not in summary
    assert "fitbit" not in summary.lower()


@pytest.mark.unit
@pytest.mark.user
def test_recent_patterns_include_rounded_sleep_steps_and_active_minutes(test_data_dir):
    from core import update_user_account
    from tests.test_helpers.test_utilities.test_user_factory import TestUserFactory

    user_id = "health-rounded-patterns-user"
    TestUserFactory.create_basic_user(user_id, test_data_dir=test_data_dir)
    update_user_account(user_id, {"features": {"google_health": "enabled"}})
    ensure_health_directory(user_id)
    save_health_signals(
        user_id,
        {
            "schema_version": 2,
            "updated_at": "2026-06-27 12:00:00",
            "signals": [
                {
                    "date": "2026-06-26",
                    "steps": 2437,
                    "activity_level": "high",
                    "steps_change_pct": 40,
                    "active_minutes": 47,
                    "confidence": "medium",
                },
                {
                    "date": "2026-06-27",
                    "sleep_recovery": "low",
                    "sleep_hours": 5.4,
                    "steps": 100,
                    "sleep_vs_baseline": "below",
                    "sleep_quality": "low",
                    "activity_level": "low",
                    "active_minutes": 47,
                    "active_intensity": "normal",
                    "resting_hr_signal": "elevated",
                    "hrv_signal": "low",
                    "confidence": "medium",
                    "message_guidance": ["use_gentle_tone"],
                    "baseline_days_used": 10,
                    "computed_at": "2026-06-27 12:00:00",
                }
            ],
        },
    )

    fixed_now = datetime.strptime("2026-06-27 08:00:00", "%Y-%m-%d %H:%M:%S")
    with patch("core.health_signals.now_datetime_full", return_value=fixed_now):
        patterns = build_recent_health_patterns(user_id)

    assert "Recent wellness patterns" in patterns
    assert "about 5.5 hours of sleep" in patterns
    assert "yesterday: about 2,400 steps (about 40% more than usual)" in patterns
    assert "about 100 steps" not in patterns
    assert "about 45 active minutes" in patterns
    assert "5.4" not in patterns
    assert "2437" not in patterns
    assert "47" not in patterns
    assert "bpm" not in patterns.lower()
    assert "rmssd" not in patterns.lower()


@pytest.mark.unit
@pytest.mark.user
def test_recent_patterns_include_multi_day_streaks(test_data_dir):
    from core import update_user_account
    from tests.test_helpers.test_utilities.test_user_factory import TestUserFactory

    user_id = "health-streak-patterns-user"
    TestUserFactory.create_basic_user(user_id, test_data_dir=test_data_dir)
    update_user_account(user_id, {"features": {"google_health": "enabled"}})
    ensure_health_directory(user_id)
    save_health_signals(
        user_id,
        {
            "schema_version": 2,
            "updated_at": "2026-06-27 12:00:00",
            "signals": [
                {
                    "date": "2026-06-25",
                    "sleep_recovery": "low",
                    "sleep_hours": 5.0,
                    "steps": 2000,
                    "sleep_vs_baseline": "below",
                    "activity_level": "low",
                    "active_intensity": "low",
                    "confidence": "medium",
                    "message_guidance": ["use_gentle_tone"],
                    "baseline_days_used": 10,
                    "computed_at": "2026-06-25 12:00:00",
                },
                {
                    "date": "2026-06-26",
                    "sleep_recovery": "low",
                    "sleep_hours": 4.5,
                    "steps": 1800,
                    "sleep_vs_baseline": "below",
                    "activity_level": "low",
                    "active_intensity": "normal",
                    "confidence": "medium",
                    "message_guidance": ["use_gentle_tone"],
                    "baseline_days_used": 10,
                    "computed_at": "2026-06-26 12:00:00",
                },
                {
                    "date": "2026-06-27",
                    "sleep_recovery": "low",
                    "sleep_hours": 5.2,
                    "steps": 2200,
                    "sleep_vs_baseline": "below",
                    "activity_level": "low",
                    "active_intensity": "low",
                    "confidence": "medium",
                    "message_guidance": ["use_gentle_tone"],
                    "baseline_days_used": 10,
                    "computed_at": "2026-06-27 12:00:00",
                },
            ],
        },
    )

    fixed_now = datetime.strptime("2026-06-27 08:00:00", "%Y-%m-%d %H:%M:%S")
    with patch("core.health_signals.now_datetime_full", return_value=fixed_now):
        patterns = build_recent_health_patterns(user_id)

    assert "shorter sleep for 3 days in a row" in patterns
    assert "lighter activity for 2 days in a row" in patterns
    assert "(about" not in patterns


@pytest.mark.unit
@pytest.mark.user
def test_user_facing_snippet_keeps_multi_day_streaks(test_data_dir):
    from core import update_user_account
    from core.health_context_builder import build_user_facing_signal_wellness_snippet
    from tests.test_helpers.test_utilities.test_user_factory import TestUserFactory

    user_id = "health-streak-snippet-user"
    TestUserFactory.create_basic_user(user_id, test_data_dir=test_data_dir)
    update_user_account(user_id, {"features": {"google_health": "enabled"}})
    ensure_health_directory(user_id)
    save_health_signals(
        user_id,
        {
            "schema_version": 2,
            "updated_at": "2026-06-27 12:00:00",
            "signals": [
                {
                    "date": "2026-06-25",
                    "sleep_recovery": "low",
                    "sleep_hours": 4.0,
                    "steps": 2000,
                    "sleep_vs_baseline": "below",
                    "activity_level": "low",
                    "active_intensity": "low",
                    "confidence": "medium",
                    "message_guidance": ["use_gentle_tone"],
                    "baseline_days_used": 10,
                    "computed_at": "2026-06-25 12:00:00",
                },
                {
                    "date": "2026-06-26",
                    "sleep_recovery": "low",
                    "sleep_hours": 4.5,
                    "steps": 1800,
                    "sleep_vs_baseline": "below",
                    "activity_level": "low",
                    "active_intensity": "normal",
                    "confidence": "medium",
                    "message_guidance": ["use_gentle_tone"],
                    "baseline_days_used": 10,
                    "computed_at": "2026-06-26 12:00:00",
                },
                {
                    "date": "2026-06-27",
                    "sleep_recovery": "low",
                    "sleep_hours": 7.0,
                    "steps": 2200,
                    "sleep_vs_baseline": "below",
                    "activity_level": "low",
                    "active_intensity": "low",
                    "confidence": "medium",
                    "message_guidance": ["use_gentle_tone"],
                    "baseline_days_used": 10,
                    "computed_at": "2026-06-27 12:00:00",
                },
            ],
        },
    )

    fixed_now = datetime.strptime("2026-06-27 08:00:00", "%Y-%m-%d %H:%M:%S")
    with patch("core.health_signals.now_datetime_full", return_value=fixed_now):
        snippet = build_user_facing_signal_wellness_snippet(user_id)

    assert "shorter sleep for 3 days in a row (about 4.5 hours of sleep)" in snippet.lower()
    assert "lighter activity for 2 days in a row (about 1,900 steps)" in snippet.lower()
    assert "lighter night" not in snippet.lower()
    assert "7 hours" not in snippet.lower()
    assert "2,200" not in snippet
    assert "~" not in snippet


@pytest.mark.unit
@pytest.mark.user
def test_latest_usable_signal_falls_back_when_today_missing(test_data_dir):
    from core import update_user_account
    from core.health_signals import get_latest_usable_signal, get_today_signal
    from tests.test_helpers.test_utilities.test_user_factory import TestUserFactory

    user_id = "health-latest-signal-user"
    TestUserFactory.create_basic_user(user_id, test_data_dir=test_data_dir)
    update_user_account(user_id, {"features": {"google_health": "enabled"}})
    ensure_health_directory(user_id)
    save_health_signals(
        user_id,
        {
            "schema_version": 2,
            "updated_at": "2026-06-29 18:27:15",
            "signals": [
                {
                    "date": "2026-06-29",
                    "sleep_recovery": "high",
                    "sleep_hours": 9.93,
                    "sleep_vs_baseline": "normal",
                    "activity_level": "low",
                    "resting_hr_signal": "normal",
                    "hrv_signal": "low",
                    "confidence": "high",
                    "message_guidance": ["use_gentle_tone"],
                    "baseline_days_used": 16,
                    "computed_at": "2026-06-29 18:27:15",
                }
            ],
        },
    )

    fixed_now = datetime.strptime("2026-06-30 11:44:00", "%Y-%m-%d %H:%M:%S")
    with patch("core.health_signals.now_datetime_full", return_value=fixed_now):
        assert get_today_signal(user_id) is None
        latest = get_latest_usable_signal(user_id)
        assert latest is not None
        assert latest["date"] == "2026-06-29"
        assert latest["sleep_recovery"] == "high"


@pytest.mark.unit
@pytest.mark.user
def test_personalized_google_health_context_uses_coarse_health(test_data_dir):
    from core import update_user_account
    from core.health_context_builder import build_personalized_google_health_context
    from tests.test_helpers.test_utilities.test_user_factory import TestUserFactory

    user_id = "health-personalized-context-user"
    TestUserFactory.create_basic_user(user_id, test_data_dir=test_data_dir)
    update_user_account(user_id, {"features": {"google_health": "enabled"}})
    ensure_health_directory(user_id)
    save_health_signals(
        user_id,
        {
            "schema_version": 2,
            "updated_at": "2026-06-29 18:27:15",
            "signals": [
                {
                    "date": "2026-06-29",
                    "sleep_recovery": "high",
                    "sleep_hours": 9.93,
                    "steps": 1820,
                    "sleep_vs_baseline": "normal",
                    "sleep_quality": "high",
                    "activity_level": "low",
                    "active_intensity": "high",
                    "active_minutes_comparable": True,
                    "resting_hr_signal": "normal",
                    "hrv_signal": "low",
                    "confidence": "high",
                    "message_guidance": ["allow_light_movement_prompt"],
                    "baseline_days_used": 16,
                    "computed_at": "2026-06-29 18:27:15",
                }
            ],
        },
    )

    fixed_now = datetime.strptime("2026-06-30 11:44:00", "%Y-%m-%d %H:%M:%S")
    with patch("core.health_signals.now_datetime_full", return_value=fixed_now):
        context = build_personalized_google_health_context(user_id)

    assert "about 10 hours of sleep" in context
    assert "about 1,800 steps" in context
    assert "sleep quality looked solid" in context
    assert "active effort was higher than usual" in context
    assert "sleep_recovery=high" not in context
    assert "9.93" not in context
    assert "1820" not in context
    assert "Recent wellness patterns" in context
    assert "wearable wellness" not in context.lower()
    assert "Primary source" not in context
    assert "Recent check-ins" not in context
    assert "%" not in context
    assert "90" not in context


@pytest.mark.unit
@pytest.mark.user
def test_personalized_context_builders_keep_sources_separate():
    from core.health_context_builder import (
        build_personalized_checkin_context,
        build_personalized_google_health_context,
        build_personalized_profile_context,
    )

    with patch(
        "checkins.checkin_data_manager.get_checkins_by_days",
        return_value=[{"submitted_at": "2026-09-16 09:00:00", "mood": 4}],
    ):
        checkin = build_personalized_checkin_context("source-test")
    assert "Recent check-ins" in checkin
    assert "mood=4" in checkin
    assert "wellness patterns" not in checkin

    with (
        patch(
            "core.health_context_builder.build_recent_health_patterns",
            return_value="Recent wellness patterns: sleep looked solid.",
        ),
        patch(
            "core.health_context_builder.build_safe_health_guidance_summary",
            return_value="Use a gentle tone.",
        ),
    ):
        with patch("core.health_signals.health_personalization_allowed", return_value=True):
            health = build_personalized_google_health_context("source-test")
    assert health == "Recent wellness patterns: sleep looked solid. Use a gentle tone."
    assert "check-in" not in health.lower()

    with patch(
        "core.get_user_data",
        return_value={
            "context": {
                "preferred_name": "River",
                "interests": ["gardening"],
                "goals": ["rest"],
                "custom_fields": {"health_conditions": ["private diagnosis"]},
            }
        },
    ):
        profile = build_personalized_profile_context("source-test")
    assert "Preferred name: River" in profile
    assert "Interests: gardening" in profile
    assert "Goals: rest" in profile
    assert '"health_conditions": ["private diagnosis"]' in profile
    assert "check-in" not in profile.lower()


@pytest.mark.unit
@pytest.mark.ai
def test_personalized_profile_includes_identity_relationships_and_custom_fields():
    from core.health_context_builder import build_personalized_profile_context

    with patch("core.get_user_data", return_value={"context": {
        "preferred_name": "River",
        "pronouns": ["they", "them"],
        "gender_identity": ["nonbinary"],
        "loved_ones": [{"name": "Sam", "relationship": "sibling", "notes": "Enjoys hiking"}],
        "custom_fields": {"health_conditions": ["migraine"], "allergies_sensitivities": ["pollen"]},
        "notes_for_ai": ["Please keep suggestions gentle."],
    }}):
        profile = build_personalized_profile_context("profile-user")
    assert "Pronouns: they, them" in profile
    assert "Gender identity: nonbinary" in profile
    assert '"name": "Sam"' in profile
    assert '"relationship": "sibling"' in profile
    assert '"notes": "Enjoys hiking"' in profile
    assert '"health_conditions": ["migraine"]' in profile
    assert '"allergies_sensitivities": ["pollen"]' in profile
    assert "Notes for support: Please keep suggestions gentle." in profile


@pytest.mark.unit
@pytest.mark.ai
def test_personalized_profile_caps_leave_room_for_every_field():
    from core.health_context_builder import (
        PERSONALIZED_PROFILE_CONTEXT_MAX_CHARS,
        build_personalized_profile_context,
    )

    fields = (
        "preferred_name", "pronouns", "gender_identity", "interests", "goals",
        "activities_for_encouragement", "loved_ones", "custom_fields", "notes_for_ai",
    )
    context = {field: "x" * 5000 for field in fields}
    with patch("core.get_user_data", return_value={"context": context}):
        profile = build_personalized_profile_context("profile-user")
    assert len(profile) < PERSONALIZED_PROFILE_CONTEXT_MAX_CHARS
    for label in (
        "Preferred name", "Pronouns", "Gender identity", "Interests", "Goals",
        "Encouraging activities", "Loved ones", "Custom fields", "Notes for support",
    ):
        assert f"{label}: " in profile
    assert "Notes for support: " + "x" * 1997 + "..." in profile
    assert "Interests: " + "x" * 997 + "..." in profile


@pytest.mark.unit
@pytest.mark.ai
def test_personalized_profile_handles_missing_fields():
    from core.health_context_builder import build_personalized_profile_context

    with patch("core.get_user_data", return_value={"context": {}}):
        assert build_personalized_profile_context("new-user") == "No profile preferences are available yet."
