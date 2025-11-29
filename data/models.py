class Obstacle:
    def __init__(self, id, name, c4, rocket, satchel, explosive_ammo, grenade):
        self.id = id
        self.name = name
        self.c4 = c4
        self.rocket = rocket
        self.satchel = satchel
        self.explosive_ammo = explosive_ammo
        self.grenade = grenade

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'c4': self.c4,
            'rocket': self.rocket,
            'satchel': self.satchel,
            'explosive_ammo': self.explosive_ammo,
            'grenade': self.grenade
        }


class Explosive:
    def __init__(self, id, name, display_name, sulfur, metal, charcoal):
        self.id = id
        self.name = name
        self.display_name = display_name
        self.sulfur = sulfur
        self.metal = metal
        self.charcoal = charcoal


class RaidCalculator:
    def __init__(self):
        self.craft_costs = {
            "c4": {"sulfur": 2200, "metal": 100, "charcoal": 1950},
            "rocket": {"sulfur": 1400, "metal": 100, "charcoal": 1950},
            "satchel": {"sulfur": 480, "metal": 80, "charcoal": 0},
            "explosive_ammo": {"sulfur": 10, "metal": 5, "charcoal": 0},
            "grenade": {"sulfur": 120, "metal": 50, "charcoal": 0}
        }

    def calculate_raid(self, selected_obstacles, selected_explosives):
        """Основной метод расчета рейда"""
        if not selected_obstacles or not selected_explosives:
            raise ValueError("Не выбраны препятствия или взрывчатка")

        explosives_needed = {}
        for exp_type in selected_explosives:
            explosives_needed[exp_type] = 0

        for obstacle_data in selected_obstacles:
            obstacle, count = obstacle_data
            for exp_type in selected_explosives:
                if hasattr(obstacle, exp_type):
                    explosives_needed[exp_type] += getattr(obstacle, exp_type) * count

        # расчет ресурсов
        total_resources = self._calculate_resources(explosives_needed)

        return {
            'explosives_needed': explosives_needed,
            'resources': total_resources,
            'selected_obstacles': selected_obstacles
        }

    def _calculate_resources(self, explosives_needed):
        """Расчет необходимых ресурсов"""
        total_sulfur = 0
        total_metal = 0
        total_charcoal = 0

        for exp_type, amount in explosives_needed.items():
            if exp_type in self.craft_costs:
                cost = self.craft_costs[exp_type]
                total_sulfur += cost["sulfur"] * amount
                total_metal += cost["metal"] * amount
                total_charcoal += cost["charcoal"] * amount

        return {
            'sulfur': total_sulfur,
            'metal': total_metal,
            'charcoal': total_charcoal
        }