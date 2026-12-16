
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


def test_fryer_operation(fryer):

    print("\nTEST FRIGGITRICE AMBACH")
    print("=" * 45)

    print("Identificazione:")
    print(fryer.equipment_id)
    print(fryer.manufacturer)
    print(fryer.model)

    print("\nAccensione friggitrice")

    fryer.turn_on()

    temperatures = []

    for second in range(1, 11):

        fryer.update(1.0)

        data = fryer.get_data()

        temperature = data["oil_temperature"]
        power = data["power_kw"]

        temperatures.append(temperature)

        print(
            f"Secondo {second:02d} | "
            f"Temperatura: {temperature:.2f} °C | "
            f"Potenza: {power:.2f} kW | "
            f"Corrente L1: {data['current_l1_a']:.2f} A | "
            f"Riscaldamento: {data['is_heating']}"
        )

        assert temperature >= 0
        assert power >= 0
        assert data["current_l1_a"] >= 0

    # Verifica che il modello termico evolva.
    assert len(set(temperatures)) > 1

    # Verifica spegnimento.
    fryer.turn_off()

    data = fryer.get_data()

    assert data["power_kw"] == pytest.approx(0.0)

    print("\nTEST COMPLETATO")


def test_fryer_temperature_does_not_increase_when_off(fryer):

    fryer.turn_on()

    for _ in range(10):
        fryer.update(1.0)

    fryer.turn_off()

    temperature_before = fryer.get_data()["oil_temperature"]

    fryer.update(60.0)

    temperature_after = fryer.get_data()["oil_temperature"]

    print("\nTEST RAFFREDDAMENTO")
    print(f"Prima: {temperature_before:.2f} °C")
    print(f"Dopo:  {temperature_after:.2f} °C")

    assert temperature_after <= temperature_before
