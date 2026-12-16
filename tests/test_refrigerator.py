
import pytest

from equipment.refrigerator_catalog import (
    create_refrigerator,
    create_all_refrigerators,
)


@pytest.fixture
def fridge():
    return create_refrigerator("44716")


def test_refrigerator_catalog():

    refrigerators = create_all_refrigerators()

    assert len(refrigerators) == 5

    for equipment_id, refrigerator in refrigerators.items():
        assert refrigerator.equipment_id == equipment_id
        assert refrigerator.nominal_power_kw > 0
        assert refrigerator.capacity_l > 0
        assert refrigerator.doors >= 1


def test_refrigerator_cools_when_on(fridge):

    fridge.turn_on()
    fridge.set_temperature(4)

    fridge.temperature = 15.0

    initial_temperature = fridge.temperature

    for _ in range(600):
        fridge.update(1.0)

    print("\nTEST RAFFREDDAMENTO")
    print(f"Temperatura iniziale: {initial_temperature:.2f} °C")
    print(f"Temperatura finale:   {fridge.temperature:.2f} °C")

    assert fridge.temperature < initial_temperature
    assert fridge.cooling_on


def test_refrigerator_thermostat_starts_compressor(fridge):

    fridge.turn_on()
    fridge.temperature = 7.0

    fridge.update(1.0)

    assert fridge.cooling_on
    assert fridge.power_kw == pytest.approx(
        fridge.compressor_power_kw
    )


def test_refrigerator_thermostat_stops_compressor(fridge):

    fridge.turn_on()
    fridge.cooling_on = True
    fridge.temperature = 3.9

    fridge.update(1.0)

    assert not fridge.cooling_on


def test_refrigerator_temperature_with_door_open():

    closed_fridge = create_refrigerator("44716")
    open_fridge = create_refrigerator("44716")

    closed_fridge.turn_on()
    open_fridge.turn_on()

    closed_fridge.temperature = 5.0
    open_fridge.temperature = 5.0

    open_fridge.set_door(True)

    for _ in range(300):
        closed_fridge.update(1.0)
        open_fridge.update(1.0)

    print("\nTEST APERTURA PORTA")
    print(f"Porta chiusa: {closed_fridge.temperature:.2f} °C")
    print(f"Porta aperta: {open_fridge.temperature:.2f} °C")

    assert open_fridge.temperature > closed_fridge.temperature


def test_refrigerator_door_closes(fridge):

    fridge.turn_on()

    fridge.set_door(True)
    assert fridge.door_open

    fridge.set_door(False)

    assert not fridge.door_open
    assert fridge.door_open_elapsed == 0.0


def test_refrigerator_manual_defrost(fridge):

    fridge.turn_on()

    result = fridge.start_defrost()

    assert result is True
    assert fridge.defrost_active
    assert not fridge.cooling_on

    initial_temperature = fridge.temperature

    fridge.update(30.0)

    assert fridge.temperature > initial_temperature
    assert fridge.power_kw == pytest.approx(
        fridge.defrost_power_kw
    )


def test_refrigerator_defrost_completion(fridge):

    fridge.turn_on()

    fridge.defrost_duration = 10.0

    assert fridge.start_defrost()

    fridge.update(10.0)

    assert not fridge.defrost_active


def test_refrigerator_energy_accounting(fridge):

    fridge.turn_on()

    for _ in range(60):
        fridge.update(1.0)

    print("\nTEST CONSUMO ENERGETICO")
    print(f"Energia: {fridge.energy_kwh:.6f} kWh")

    assert fridge.energy_kwh > 0


def test_refrigerators_are_independent():

    refrigerators = create_all_refrigerators()

    fridge_1 = refrigerators["44716"]
    fridge_2 = refrigerators["44801"]

    fridge_1.turn_on()
    fridge_1.temperature = 15.0

    for _ in range(60):
        fridge_1.update(1.0)

    assert fridge_1.is_on
    assert not fridge_2.is_on

    assert fridge_1.temperature != fridge_2.temperature
