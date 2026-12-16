
import json

import pytest

from scheduling.daily_schedule import DailySchedule


@pytest.fixture
def schedule(tmp_path):

    config = {
        "passengers": 3000,

        "simulation": {
            "start_time": "03:30",
            "time_scale": 1.0
        },

        "meals": {
            "breakfast": {
                "name": "Colazione"
            }
        },

        "equipment_profiles": {
            "fryers": {
                "meals": {
                    "breakfast": {
                        "start": "05:00",
                        "end": "10:00"
                    }
                }
            },

            "refrigeration": {
                "always_available": True
            }
        },

        "default_equipment_settings": {
            "enabled": True,
            "startup_delay_seconds": 0
        },

        "equipment_overrides": {
            "FRYER_01": {
                "startup_delay_seconds": 300
            },

            "FRYER_02": {
                "startup_delay_seconds": 600
            },

            "FRYER_CUSTOM": {
                "meals": {
                    "breakfast": {
                        "start": "06:00",
                        "end": "09:00"
                    }
                }
            }
        }
    }

    path = tmp_path / "daily_operation.json"

    path.write_text(
        json.dumps(config),
        encoding="utf-8"
    )

    return DailySchedule(path)


def test_start_time(schedule):

    assert schedule.get_start_seconds() == 12600


def test_passengers(schedule):

    assert schedule.get_passengers() == 3000


def test_breakfast_window(schedule):

    windows = schedule.get_equipment_windows(
        "FRYER_01",
        "fryers"
    )

    assert schedule.is_time_active(
        windows,
        5 * 3600 + 300,
        300
    )


def test_startup_delay(schedule):

    windows = schedule.get_equipment_windows(
        "FRYER_01",
        "fryers"
    )

    # 05:04:59: ancora spento
    assert not schedule.is_time_active(
        windows,
        5 * 3600 + 299,
        300
    )

    # 05:05:00: acceso
    assert schedule.is_time_active(
        windows,
        5 * 3600 + 300,
        300
    )


def test_independent_equipment_schedule(schedule):

    first = schedule.get_equipment_profile(
        "FRYER_01",
        "fryers"
    )

    second = schedule.get_equipment_profile(
        "FRYER_CUSTOM",
        "fryers"
    )

    first_windows = schedule.get_equipment_windows(
        "FRYER_01",
        "fryers"
    )

    second_windows = schedule.get_equipment_windows(
        "FRYER_CUSTOM",
        "fryers"
    )

    assert first["startup_delay_seconds"] == 300

    assert first_windows[0]["start"] == "05:00"
    assert second_windows[0]["start"] == "06:00"


def test_refrigeration_always_available(schedule):

    profile = schedule.get_equipment_profile(
        "REFRIGERATOR_01",
        "refrigeration"
    )

    assert profile["always_available"] is True


def test_midnight_crossing(schedule):

    windows = [
        {
            "start": "22:00",
            "end": "02:00"
        }
    ]

    assert schedule.is_time_active(
        windows,
        30 * 60
    )

    assert not schedule.is_time_active(
        windows,
        3 * 3600
    )


def test_disabled_equipment(schedule):

    profile = schedule.get_equipment_profile(
        "FRYER_01",
        "fryers"
    )

    assert profile["enabled"] is True
