from clothing import WEATHER, Top, Bottom, Jacket

SEASONS = {"winter", "spring", "summer", "fall"}

class OutfitGenerator:
    def __init__(self, closet, vibe_rule):
        self._closet = closet
        self._listeners = []
        self._vibe_rule = vibe_rule

    def set_vibe_rule(self, vibe_rule):
        self._vibe_rule = vibe_rule 

    def add_outfit_listener(self, listener):
        self._listeners.append(listener)


    def generate(self, weather, temperature, season):
        weather = weather.lower()
        season = season.lower()

        if weather not in WEATHER:
            raise ValueError(f"{weather} is invalid, please enter sunny, rainy, cloudy, or snowy")
        if season not in SEASONS:
            raise ValueError(f"{season} is invalid, please enter winter, spring, summer, or fall")

        if not -30 <= temperature <= 110:
            raise ValueError(f"{temperature} is invalid, please enter a temperature between -30 and 110F")

        required = [Top, Bottom]

        if weather == "rainy" or   temperature <= 70:
            required.append(Jacket)

        outfit = {}
        for category in required:
            match = self._find_match(category, weather, temperature, season)
            if match is None:
                for listener in self._listeners:
                    listener.outfit_failed(f"Please add a {category.__name__} that works with this temperature, weather, season, and vibe")
                return None
            outfit[category.__name__] = match

        for listener in self._listeners:
            listener.outfit_ready(outfit)
        return outfit



    def _find_match(self, category, weather, temperature, season):
        proper_clothing = [
            item for item in self._closet.get_items()
            if isinstance(item, category)
            and item.matches_season(season)
            and item.is_suitable(weather, temperature)
            ]
        return self._vibe_rule.pick(proper_clothing)