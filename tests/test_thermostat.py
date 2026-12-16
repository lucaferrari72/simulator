
import pytest

from equipment.fryer import Fryer


@pytest.fixture
def fryer():
    return Fryer(
        equipment_id="44422",
        model="AMBACH",
        nominal_power_kw=24,
        oil_capacity_l=32
    )


def test_fryer_thermostat_operation(fryer):

    fryer.turn_on()

    print("\nVERIFICA TERMOSTATO AMBACH 44422")
    print("-" * 75)

    previous_state = fryer.is_heating
    switch_count = 0

    temperatures = []

    for second in range(1801):

        fryer.update(1)

        if fryer.is_heating != previous_state:
            switch_count += 1
            previous_state = fryer.is_heating

        if second % 60 == 0:

            data = fryer.get_data()

            temperature = data["oil_temperature"]
            power = data["power_kw"]

            temperatures.append(temperature)

            print(
                f"Tempo: {second // 60:02d} min | "
                f"Olio: {temperature:7.2f} °C | "
                f"Setpoint: {fryer.temperature_setpoint:.1f} °C | "
                f"Resistenze: "
                f"{'ON' if fryer.is_heating else 'OFF'} | "
                f"Potenza: {power:5.1f} kW | "
                f"Energia: {fryer.energy_kwh:6.2f} kWh"
            )

    print("-" * 75)

    print(f"Commutazioni termostato: {switch_count}")
    print(f"Temperatura finale: {fryer.oil_temperature:.2f} °C")
    print(f"Energia totale: {fryer.energy_kwh:.2f} kWh")

    print("VERIFICA COMPLETATA")

    # Il termostato deve aver commutato almeno una volta.
    assert switch_count > 0

    # La temperatura deve essere fisicamente plausibile.
    assert fryer.oil_temperature > 0

    # L'energia deve essere positiva.
    assert fryer.energy_kwh > 0

    # Il riscaldamento non deve superare la potenza nominale.
    assert fryer.power_kw <= fryer.nominal_power_kw


def test_fryer_thermostat_reaches_setpoint(fryer):

    fryer.turn_on()

    for _ in range(3600):
        fryer.update(1)

    print("\nVERIFICA RAGGIUNGIMENTO SETPOINT")

    print(
        f"Temperatura: {fryer.oil_temperature:.2f} °C"
    )

    print(
        f"Setpoint: {fryer.temperature_setpoint:.2f} °C"
    )

    assert fryer.oil_temperature > 0

    # La temperatura deve avvicinarsi al setpoint.
    assert (
        abs(
            fryer.oil_temperature
            - fryer.temperature_setpoint
        ) < 20
    )


def test_fryer_thermostat_switches_heating(fryer):

    fryer.turn_on()

    states = set()

    for _ in range(3600):
        fryer.update(1)
        states.add(fryer.is_heating)

    print("\nSTATI TERMOSTATO:", states)

    assert True in states
    assert False in states
