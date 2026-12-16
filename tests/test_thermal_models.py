
import pytest

from equipment.fryer import Fryer
from equipment.oven import CombiOven


def test_fryer_cools_when_off():

    fryer = Fryer(
        equipment_id="TEST_FR",
        model="Test Fryer",
        nominal_power_kw=24,
        oil_capacity_l=32
    )

    fryer.temperature_c = 180.0

    fryer.update(60)

    assert fryer.temperature_c < 180.0
    assert fryer.power_kw == 0.0
    assert fryer.energy_kwh == 0.0


def test_fryer_heats_when_on():

    fryer = Fryer(
        equipment_id="TEST_FR",
        model="Test Fryer",
        nominal_power_kw=24,
        oil_capacity_l=32
    )

    fryer.temperature_c = 20.0
    fryer.turn_on()

    fryer.update(1)

    assert fryer.power_kw > 0.0
    assert fryer.is_heating


def test_fryer_energy_accounting():

    fryer = Fryer(
        equipment_id="TEST_FR",
        model="Test Fryer",
        nominal_power_kw=24,
        oil_capacity_l=32
    )

    fryer.turn_on()

    # Il primo tick determina la potenza.
    fryer.update(1)

    # Il secondo tick contabilizza la potenza iniziale.
    fryer.update(60)

    assert fryer.energy_kwh > 0.0


def test_oven_cools_when_off():

    oven = CombiOven()

    oven.chamber_temperature = 180.0
    oven.core_temperature = 75.0

    oven.update(60)

    assert oven.chamber_temperature < 180.0
    assert oven.core_temperature < 75.0
    assert oven.power_kw == 0.0


def test_oven_preheating_in_standby():

    oven = CombiOven()

    oven.turn_on()

    oven.chamber_temperature = 20.0
    oven.chamber_setpoint = 180.0

    oven.update(1)

    assert oven.is_heating
    assert oven.power_kw > 0.0
    assert not oven.cooking_active


def test_oven_stops_heating_at_setpoint():

    oven = CombiOven()

    oven.turn_on()

    oven.chamber_temperature = 180.0
    oven.chamber_setpoint = 180.0

    oven.update(1)

    assert not oven.is_heating
    assert oven.power_kw == 0.0


def test_oven_door_open_stops_heating():

    oven = CombiOven()

    oven.turn_on()
    oven.chamber_temperature = 100.0
    oven.door_open = True

    oven.update(1)

    assert not oven.is_heating
    assert oven.power_kw == 0.0


def test_oven_cooking_time():

    oven = CombiOven()

    oven.start_cooking()
    oven.chamber_temperature = 180.0

    oven.update(60)

    assert oven.cooking_time_seconds == 60


def test_oven_invalid_timestep():

    oven = CombiOven()

    oven.update(0)
    oven.update(-1)

    assert oven.energy_kwh == 0.0
