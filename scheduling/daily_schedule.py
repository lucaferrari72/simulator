
import json
import logging
import re
from pathlib import Path

logger = logging.getLogger(__name__)


class DailySchedule:

    MEAL_NAMES = ("breakfast", "lunch", "dinner")

    def __init__(self, config_path="profiles/daily_operation.json"):
        self.config_path = Path(config_path)

        if not self.config_path.is_absolute():
            project_root = Path(__file__).resolve().parent.parent
            self.config_path = project_root / self.config_path

        self.config = self.load()

    def load(self):
        if not self.config_path.exists():
            raise FileNotFoundError(
                f"Configurazione non trovata: {self.config_path}"
            )

        with self.config_path.open("r", encoding="utf-8") as file:
            config = json.load(file)

        self._validate_config(config)
        return config

    @staticmethod
    def _validate_config(config):
        if not isinstance(config, dict):
            raise ValueError("La configurazione deve essere un oggetto JSON")

        simulation = config.get("simulation", {})
        time_scale = float(simulation.get("time_scale", 1.0))

        if time_scale <= 0:
            raise ValueError("time_scale deve essere positivo")

        for section in ("equipment_profiles", "equipment_overrides"):
            if not isinstance(config.get(section, {}), dict):
                raise ValueError(f"{section} deve essere un oggetto JSON")

    @staticmethod
    def time_to_minutes(value):
        if not isinstance(value, str):
            raise ValueError("L'orario deve essere una stringa")

        match = re.fullmatch(r"(\d{1,2}):(\d{2})", value)

        if not match:
            raise ValueError(
                f"Formato orario non valido (HH:MM): {value}"
            )

        hours = int(match.group(1))
        minutes = int(match.group(2))

        if not (0 <= hours <= 23 and 0 <= minutes <= 59):
            raise ValueError(f"Orario fuori intervallo: {value}")

        return hours * 60 + minutes

    def get_start_time(self):
        return self.config.get(
            "simulation", {}
        ).get("start_time", "05:30")

    def get_start_seconds(self):
        return self.time_to_minutes(
            self.get_start_time()
        ) * 60

    def get_passengers(self):
        return int(self.config.get("passengers", 3000))

    def get_time_scale(self):
        value = float(
            self.config.get("simulation", {}).get(
                "time_scale", 1.0
            )
        )

        if value <= 0:
            raise ValueError("time_scale deve essere positivo")

        return value

    def get_meals(self):
        return self.config.get("meals", {})

    def get_meal(self, meal_name):
        return self.get_meals().get(meal_name)

    def get_equipment_override(self, equipment_id):
        return self.config.get(
            "equipment_overrides", {}
        ).get(str(equipment_id), {})

    def get_equipment_profile(self, equipment_id, category):
        """
        Restituisce la configurazione effettiva di un equipment.

        Priorità:
        1. Configurazione individuale.
        2. Configurazione della categoria.
        3. Configurazione predefinita.
        """

        defaults = self.config.get(
            "default_equipment_settings", {}
        )

        category_config = self.config.get(
            "equipment_profiles", {}
        ).get(category, {})

        individual = self.get_equipment_override(equipment_id)

        result = {
            "enabled": defaults.get("enabled", True),
            "always_available": category_config.get(
                "always_available", False
            ),
            "startup_delay_seconds": defaults.get(
                "startup_delay_seconds", 0
            ),
            "meals": {}
        }

        result["startup_delay_seconds"] = category_config.get(
            "startup_delay_seconds",
            result["startup_delay_seconds"]
        )

        category_meals = category_config.get("meals", {})

        # Compatibilità con la vecchia configurazione:
        # liste di intervalli start/end.
        if not category_meals and isinstance(category_config, list):
            result["windows"] = category_config
        else:
            result["windows"] = None
            result["meals"] = dict(category_meals)

        # Configurazione individuale.
        result.update({
            key: value
            for key, value in individual.items()
            if key != "meals"
        })

        if "meals" in individual:
            result["meals"] = {
                **result["meals"],
                **individual["meals"]
            }
            result["windows"] = None

        return result

    def get_equipment_windows(self, equipment_id, category):
        profile = self.get_equipment_profile(
            equipment_id, category
        )

        if profile.get("windows") is not None:
            return profile["windows"]

        windows = []

        for meal_name, window in profile.get("meals", {}).items():
            if window:
                item = dict(window)
                item["meal"] = meal_name
                windows.append(item)

        return windows

    def get_windows(self, category):
        """
        Metodo legacy per mantenere la compatibilità
        con il vecchio scheduler.
        """

        category_config = self.config.get(
            "equipment_profiles", {}
        ).get(category, {})

        if isinstance(category_config, list):
            return category_config

        meals = category_config.get("meals", {})

        return [
            dict(window, meal=meal_name)
            for meal_name, window in meals.items()
            if window
        ]

    def is_time_active(
        self,
        windows,
        simulation_seconds,
        default_delay=0
    ):
        """
        Verifica se almeno una fascia è attiva.

        Il ritardo viene applicato rispetto all'inizio
        della singola fascia oraria.

        Supporta anche intervalli oltre la mezzanotte.
        """

        current_time = float(simulation_seconds)

        if not windows:
            return False

        for window in windows:
            start = self.time_to_minutes(window["start"]) * 60
            end = self.time_to_minutes(window["end"]) * 60

            delay = int(
                window.get(
                    "startup_delay_seconds",
                    default_delay
                )
            )

            if delay < 0:
                raise ValueError("Il ritardo non può essere negativo")

            if start == end:
                # Fascia di 24 ore.
                if current_time >= start + delay:
                    return True
                continue

            day_start = (
                int(current_time // 86400) * 86400
            )

            for offset in (-86400, 0):
                absolute_start = day_start + offset + start

                if end > start:
                    absolute_end = day_start + offset + end
                else:
                    absolute_end = day_start + offset + 86400 + end

                effective_start = absolute_start + delay

                if effective_start <= current_time < absolute_end:
                    return True

        return False

    def get_random_seed(self):
        return int(
            self.config.get("simulation", {}).get(
                "random_seed", 12345
            )
        )

    def get_status(self):
        return {
            "passengers": self.get_passengers(),
            "start_time": self.get_start_time(),
            "time_scale": self.get_time_scale(),
            "meals": list(self.get_meals().keys()),
            "equipment_profiles": len(
                self.config.get("equipment_profiles", {})
            ),
            "equipment_overrides": len(
                self.config.get("equipment_overrides", {})
            )
        }
