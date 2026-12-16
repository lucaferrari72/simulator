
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


def test_fryer_electrical_data(fryer):

    print("\nTEST ELETTRICO AMBACH 44422")
    print("=" * 55)

    # Accensione e aggiornamento
    fryer.turn_on()
    fryer.update(1)

    data = fryer.get_electrical_data()

    print(f"Tensione:        {data['voltage_v']:.1f} V")
    print(f"Frequenza:       {data['frequency_hz']:.1f} Hz")
    print(f"Fase L1:         {data['current_l1_a']:.2f} A")
    print(f"Fase L2:         {data['current_l2_a']:.2f} A")
    print(f"Fase L3:         {data['current_l3_a']:.2f} A")
    print(f"Potenza:         {data['power_kw']:.2f} kW")
    print(f"Energia:         {data['energy_kwh']:.5f} kWh")
    print(f"Fattore potenza: {data['power_factor']:.2f}")

    # Verifica presenza dati
    assert data["voltage_v"] > 0
    assert data["frequency_hz"] > 0
    assert data["current_l1_a"] >= 0
    assert data["current_l2_a"] >= 0
    assert data["current_l3_a"] >= 0
    assert data["power_kw"] >= 0
    assert data["energy_kwh"] >= 0

    print("\nVERIFICA SPEGNIMENTO")

    fryer.turn_off()

    data = fryer.get_electrical_data()

    print(f"Potenza dopo OFF: {data['power_kw']:.2f} kW")
    print(f"Corrente L1 dopo OFF: {data['current_l1_a']:.2f} A")

    assert data["power_kw"] == pytest.approx(0.0)
    assert data["current_l1_a"] == pytest.approx(0.0)
    assert data["current_l2_a"] == pytest.approx(0.0)
    assert data["current_l3_a"] == pytest.approx(0.0)

    print("\nTEST COMPLETATO")
