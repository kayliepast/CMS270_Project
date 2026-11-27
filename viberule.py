from abc import ABC, abstractmethod
import random 

class VibeRule(ABC):
    @abstractmethod
    def pick(self, proper_clothing):
        """choose an item that works with the vibe, return none if not applicable"""
        pass


class Fancy(VibeRule):
    def pick(self, proper_clothing):
        matches = [
            item for item in proper_clothing
            if item.get_fabric().strip().lower()
            in {"silk", "wool", "linen", "chiffon", "leather"}
            and item.get_color().strip().lower()
            in {"black", "white", "navy", "burgundy", "cream"}
        ]
        return random.choice(matches) if matches else None


class Casual(VibeRule):
    def pick(self, proper_clothing):
        matches = [
            item for item in proper_clothing
            if item.get_fabric().strip().lower()
            in {"cotton", "linen", "polyester", "denim"}     
        ]
        return random.choice(matches) if matches else None
  

class Comfy(VibeRule):
    def pick(self, proper_clothing):
        matches = [
            item for item in proper_clothing
            if item.get_fabric().strip().lower()
            in {"cotton", "fleece", "knit"}
            and item.get_color().strip().lower()
            in {"gray", "beige", "white", "blue"}
        ]
        return random.choice(matches) if matches else None
