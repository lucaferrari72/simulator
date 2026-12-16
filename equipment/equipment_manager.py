
    def get_instantaneous_power(self):
        """
        Restituisce i dati elettrici istantanei
        e il consumo dell'ultimo intervallo
        di ogni apparecchiatura.
        """

        equipment_data = {}
        total_power_kw = 0.0

        for equipment_id, equipment in self.equipment.items():

            data = equipment.get_data()

            is_on = bool(data.get("is_on", False))

            power_kw = float(
                data.get("power_kw", 0.0) or 0.0
            )

            if not is_on:
                power_kw = 0.0

            # Potenza effettiva durante l'intervallo appena trascorso
            interval_power_kw = float(
                data.get("interval_power_kw", power_kw) or 0.0
            )

            # Energia effettiva dell'intervallo
            interval_energy_kwh = data.get(
                "interval_energy_kwh"
            )

            if interval_energy_kwh is None:
                interval_energy_kwh = (
                    interval_power_kw * 1.0 / 3600.0
                )

            interval_energy_kwh = float(
                interval_energy_kwh
            )

            if not is_on and not data.get("interval_energy_kwh"):
                interval_energy_kwh = 0.0

            equipment_data[equipment_id] = {
                "equipment_id": equipment_id,
                "power_kw": round(power_kw, 4),
                "interval_power_kw": round(
                    interval_power_kw, 4
                ),
                "interval_energy_kwh": round(
                    interval_energy_kwh, 10
                ),
                "total_energy_kwh": round(
                    float(data.get("energy_kwh", 0.0) or 0.0),
                    8
                ),
                "is_on": is_on
            }

            total_power_kw += power_kw

        return {
            "equipment": equipment_data,
            "total_power_kw": round(total_power_kw, 4)
        }
