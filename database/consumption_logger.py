
import csv
from datetime import datetime
from pathlib import Path


class ConsumptionLogger:
    """
    Registra la potenza istantanea e l'energia consumata
    da ogni apparecchiatura.

    Timestamp: orologio reale del PC.
    Energia: tempo simulato.

    Utilizza interval_energy_kwh quando disponibile.
    In alternativa calcola il consumo dalla potenza.
    """

    def __init__(self, output_dir="database/consumption"):

        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

        session_id = datetime.now().astimezone().strftime(
            "%Y%m%d_%H%M%S_%f"
        )

        self.file_path = (
            self.output_dir /
            f"consumption_{session_id}.csv"
        )

        self.total_energy = {}

        self.fields = [
            "timestamp_pc",
            "simulation_seconds",
            "equipment_id",
            "is_on",
            "power_kw",
            "interval_energy_kwh",
            "total_energy_kwh"
        ]

        self._create_file()

    def _create_file(self):

        with open(
            self.file_path,
            mode="w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=self.fields
            )

            writer.writeheader()

    def record(
        self,
        simulation_seconds,
        dt_seconds,
        instantaneous_power
    ):

        if dt_seconds <= 0:
            raise ValueError("dt_seconds deve essere positivo")

        timestamp = datetime.now().astimezone().isoformat(
            timespec="milliseconds"
        )

        equipment_data = instantaneous_power.get(
            "equipment", {}
        )

        rows = []

        for equipment_id, data in equipment_data.items():

            is_on = bool(data.get("is_on", False))

            power_kw = float(
                data.get("power_kw", 0.0)
            )

            if not is_on:
                power_kw = 0.0

            # Utilizza il consumo effettivo dell'intervallo
            # quando l'apparecchiatura lo fornisce.
            if "interval_energy_kwh" in data:

                interval_energy = float(
                    data["interval_energy_kwh"]
                )

            else:

                # Compatibilità con apparecchiature
                # che non espongono ancora il dato.
                interval_power = float(
                    data.get("interval_power_kw", power_kw)
                )

                interval_energy = (
                    interval_power * dt_seconds / 3600.0
                )

            if interval_energy < 0:
                raise ValueError(
                    f"Consumo negativo: {equipment_id}"
                )

            if equipment_id not in self.total_energy:
                self.total_energy[equipment_id] = 0.0

            self.total_energy[equipment_id] += interval_energy

            rows.append({
                "timestamp_pc": timestamp,
                "simulation_seconds": round(
                    simulation_seconds, 3
                ),
                "equipment_id": equipment_id,
                "is_on": int(is_on),
                "power_kw": round(power_kw, 4),
                "interval_energy_kwh": round(
                    interval_energy, 8
                ),
                "total_energy_kwh": round(
                    self.total_energy[equipment_id], 8
                )
            })

        with open(
            self.file_path,
            mode="a",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=self.fields
            )

            writer.writerows(rows)
            file.flush()

    def get_file_path(self):
        return str(self.file_path)

    def get_total_energy(self):
        return self.total_energy.copy()
