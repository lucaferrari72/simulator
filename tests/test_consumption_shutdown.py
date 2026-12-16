from equipment.equipment_manager import EquipmentManager
from simulation_engine import SimulationEngine


class MockEquipment:
    def __init__(self, equipment_id, power_kw):
        self.equipment_id = equipment_id
        self.power_kw = power_kw
        self.energy_kwh = 0.0
        self.is_on = True

    def update(self, dt_seconds):
        if self.is_on:
            self.energy_kwh += self.power_kw * dt_seconds / 3600

    def turn_off(self):
        self.is_on = False

    def get_data(self):
        return {
            "equipment_id": self.equipment_id,
            "power_kw": self.power_kw if self.is_on else 0.0,
            "energy_kwh": self.energy_kwh,
            "is_on": self.is_on,
        }


def test_consumption_after_shutdown():
    manager = EquipmentManager()
    fryer = MockEquipment("FRYER_01", 12.0)

    manager.add_equipment(fryer)
    engine = SimulationEngine(manager)

    engine.step(1.0)
    engine.step(1.0)

    previous_energy = fryer.energy_kwh

    manager.turn_off("FRYER_01")
    result = engine.step(1.0)

    electrical = result["instantaneous_power"]

    fryer_data = next(
        item for item in electrical
        if item["equipment_id"] == "FRYER_01"
    )

    assert fryer_data["power_kw"] == 0.0
    assert fryer.energy_kwh == previous_energy
