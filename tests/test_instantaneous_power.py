from equipment.equipment_manager import EquipmentManager
from simulation_engine import SimulationEngine


class MockEquipment:

    def __init__(self, equipment_id, power_kw):
        self.equipment_id = equipment_id
        self.power_kw = power_kw
        self.is_on = power_kw > 0

    def update(self, dt_seconds):
        pass

    def get_data(self):
        return {
            "power_kw": self.power_kw,
            "is_on": self.is_on
        }

    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False
        self.power_kw = 0.0


def test_instantaneous_power_per_equipment():

    manager = EquipmentManager()

    manager.add_equipment(
        MockEquipment("FRIDGE_01", 1.8)
    )

    manager.add_equipment(
        MockEquipment("FRYER_01", 12.0)
    )

    manager.add_equipment(
        MockEquipment("OVEN_01", 9.0)
    )

    engine = SimulationEngine(manager)

    result = engine.step(1.0)

    electrical = result["instantaneous_power"]

    assert electrical["equipment"]["FRIDGE_01"]["power_kw"] == 1.8
    assert electrical["equipment"]["FRYER_01"]["power_kw"] == 12.0
    assert electrical["equipment"]["OVEN_01"]["power_kw"] == 9.0

    assert electrical["total_power_kw"] == 22.8


def test_instantaneous_power_after_equipment_shutdown():

    manager = EquipmentManager()

    fryer = MockEquipment("FRYER_01", 12.0)

    manager.add_equipment(fryer)

    engine = SimulationEngine(manager)

    engine.step(1.0)

    manager.turn_off("FRYER_01")

    result = engine.step(1.0)

    electrical = result["instantaneous_power"]

    assert electrical["equipment"]["FRYER_01"]["power_kw"] == 0.0

    assert electrical["total_power_kw"] == 0.0
