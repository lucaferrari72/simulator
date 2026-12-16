
import logging
from collections import deque

logger = logging.getLogger(__name__)


class EquipmentScheduler:

    def __init__(
        self,
        equipment_manager,
        daily_schedule,
        max_log_size=1000
    ):
        self.manager = equipment_manager
        self.schedule = daily_schedule

        self.enabled = True

        self.equipment_categories = {}
        self.current_simulation_seconds = 0.0

        self.transition_log = deque(
            maxlen=max_log_size
        )

        # Compatibilità con SimulationEngine.reset()
        self.previous_states = {}

        self._classify_equipment()

    # =====================================
    # CLASSIFICAZIONE
    # =====================================

    def classify(self, equipment_id, equipment):

        searchable = " ".join([
            str(equipment_id),
            type(equipment).__name__,
            str(getattr(equipment, "manufacturer", "")),
            str(getattr(equipment, "model", ""))
        ]).lower().replace("-", "_").replace(" ", "_")

        categories = [
            ("refrigeration", [
                "refrigerator",
                "refrigeration",
                "refriger",
                "freezer",
                "fridge"
            ]),
            ("dishwashing", [
                "dishwasher",
                "dishwashing"
            ]),
            ("ventilation", [
                "hood",
                "ventilation",
                "extractor",
                "exhaust",
                "cappa"
            ]),
            ("boiling_kettles", [
                "boiling_kettle",
                "boilingkettle",
                "kettle",
                "boiler"
            ]),
            ("bratt_pans", [
                "bratt_pan",
                "brattpan",
                "bratt"
            ]),
            ("infrared_grills", [
                "infrared_grill",
                "infraredgrill",
                "infrared"
            ]),
            ("frytops", [
                "frytop",
                "fry_top"
            ]),
            ("solid_tops", [
                "solid_top",
                "solidtop"
            ]),
            ("induction", [
                "induction"
            ]),
            ("fryers", [
                "fryer",
                "fryers",
                "deep_fry"
            ]),
            ("ovens", [
                "oven",
                "ovens",
                "combi_oven",
                "convection"
            ])
        ]

        for category, keywords in categories:
            if any(keyword in searchable for keyword in keywords):
                return category

        return "unknown"

    def _classify_equipment(self):

        logger.info(
            "========== EQUIPMENT CLASSIFICATION =========="
        )

        totals = {}

        for equipment_id, equipment in self.manager.equipment.items():

            category = self.classify(
                equipment_id,
                equipment
            )

            self.equipment_categories[equipment_id] = category

            totals[category] = totals.get(category, 0) + 1

            logger.info(
                "%s -> %s",
                equipment_id,
                category
            )

        logger.info("========== CATEGORY TOTALS ==========")

        for category, count in sorted(totals.items()):
            logger.info("%s: %s", category, count)

    # =====================================
    # STATO APPARECCHIATURA
    # =====================================

    def is_equipment_on(self, equipment_id):

        equipment = self.manager.get_equipment(equipment_id)

        return bool(
            equipment.get_data().get("is_on", False)
        )

    # =====================================
    # CONFIGURAZIONE INDIVIDUALE
    # =====================================

    def get_equipment_profile(self, equipment_id):

        category = self.equipment_categories.get(
            equipment_id,
            "unknown"
        )

        return self.schedule.get_equipment_profile(
            equipment_id,
            category
        )

    # =====================================
    # PROGRAMMAZIONE
    # =====================================

    def should_be_on(self, equipment_id, simulation_seconds):

        profile = self.get_equipment_profile(equipment_id)

        if not profile.get("enabled", True):
            return False

        if profile.get("always_available", False):
            return True

        windows = self.schedule.get_equipment_windows(
            equipment_id,
            self.equipment_categories[equipment_id]
        )

        if not windows:
            return False

        default_delay = int(
            profile.get("startup_delay_seconds", 0)
        )

        return self.schedule.is_time_active(
            windows,
            simulation_seconds,
            default_delay
        )

    # =====================================
    # AGGIORNAMENTO AUTOMATICO
    # =====================================

    def update(self, simulation_seconds):

        if not self.enabled:
            return

        minute = int(simulation_seconds // 60) % 1440
        self.current_simulation_seconds = float(simulation_seconds)

        for equipment_id in self.manager.equipment:

            mode = self.manager.get_mode(equipment_id)

            # I comandi manuali hanno priorità.
            if mode != "AUTO":
                continue

            desired_state = self.should_be_on(
                equipment_id,
                simulation_seconds
            )

            current_state = self.is_equipment_on(
                equipment_id
            )

            if desired_state == current_state:
                continue

            self.manager.set_auto_state(
                equipment_id,
                desired_state
            )

            action = "ON" if desired_state else "OFF"

            transition = {
                "time": simulation_seconds,
                "time_hhmm": (
                    f"{minute // 60:02d}:"
                    f"{minute % 60:02d}"
                ),
                "equipment_id": equipment_id,
                "category": self.equipment_categories.get(
                    equipment_id,
                    "unknown"
                ),
                "action": action,
                "mode": mode
            }

            self.transition_log.append(transition)

            self.previous_states[equipment_id] = desired_state

            logger.info(
                "[%s] Equipment %s -> %s AUTO",
                transition["time_hhmm"],
                equipment_id,
                action
            )

    # =====================================
    # CONTROLLO AUTOMAZIONE
    # =====================================

    def enable(self):

        self.enabled = True

    def disable(self):

        self.enabled = False

    # =====================================
    # REPORT
    # =====================================

    def get_status(self):

        active = sum(
            1
            for equipment_id in self.manager.equipment
            if self.is_equipment_on(equipment_id)
        )

        pending = sum(
            1
            for equipment_id in self.manager.equipment
            if (
                self.manager.get_mode(equipment_id) == "AUTO"
                and not self.is_equipment_on(equipment_id)
                and self.should_be_on(
                    equipment_id,
                    self.current_simulation_seconds
                )
            )
        )

        return {
            "enabled": self.enabled,
            "equipment_count": len(
                self.equipment_categories
            ),
            "active_equipment": active,
            "transitions": len(self.transition_log),
            "categories": self.equipment_categories.copy(),
            "recent_transitions": list(
                self.transition_log
            )[-10:],
            "pending_equipment": selt.pending_equipment
        }
