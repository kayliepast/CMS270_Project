import pytest

from clothing import Top, Bottom, Jacket
from outfitgenerator import OutfitGenerator
from listener import OutfitListener
from closet import Closet
from main import ConsoleOutfitListener

tshirt = Top("T-shirt", "white", "cotton", ["summer", "fall"])
sweater = Top("Sweater", "blue", "knit", ["fall", "winter"])
jeans = Bottom("Jeans", "Black", "denim", ["summer", "fall", "winter"])
trousers = Bottom("Trousers", "brown", "linen", ["spring", "summer", "fall"])
waterproof_jacket = Jacket("Jacket", "pink", "Polyester", ["fall", "winter", "spring", "summer"], waterproof = True)
leather_jacket = Jacket("Jacket", "black", "leather", ["fall", "winter"], waterproof = False)

def make_generator(*items):
    closet = Closet()
    for item in items:
        closet.add_item(item)
    generator = OutfitGenerator(closet)
    generator.add_outfit_listener(ConsoleOutfitListener())
    return generator

def test_over70_no_jacket():
    outfit = make_generator(tshirt, sweater, jeans, waterproof_jacket).generate("sunny", 75,"summer")
    assert outfit is not None
    assert "Jacket" not in outfit

def test_under70_with_jacket():
    outfit = make_generator(tshirt, sweater, jeans, waterproof_jacket).generate("sunny", 65, "summer")
    assert outfit is not None
    assert "Jacket" in outfit

def test_over70_with_jacket():
    outfit = make_generator(tshirt, sweater, jeans, waterproof_jacket).generate("rainy", 75, "summer")
    assert outfit is not None
    assert "Jacket" in outfit

def test_heavy_fabric_temp():
    assert sweater.is_suitable("sunny", 75) is False
    assert sweater.is_suitable("sunny", 59) is True

def test_light_fabric_temp():
    assert trousers.is_suitable("sunny", 75) is True
    assert trousers.is_suitable("sunny", 59) is False



def test_nonclothing_rejected():
    closet = Closet()

    with pytest.raises(TypeError):
        closet.add_item("shirt")



# tests to make sure generator calls listener
class RecordingListener(OutfitListener):
    def __init__(self):
        self.ready = []
        self.failed = []

    def outfit_ready(self, outfit):
        self.ready.append(outfit)

    def outfit_failed(self, message):
        self.failed.append(message)

def test_outfit_ready_listener_called():
    listener = RecordingListener()
    generator = make_generator(tshirt, jeans, waterproof_jacket)
    generator.add_outfit_listener(listener)

    outfit = generator.generate("sunny", 75, "summer")

    assert outfit == {"Top": tshirt, "Bottom": jeans}
    assert listener.ready == [outfit]
    assert listener.failed == []


@pytest.mark.parametrize(
    "weather, temperature, season, expected_message ",
    [
        ("windy", 75, "summer", "windy"),
        ("sunny", 75, "monsoon", "monsoon"),
        ("sunny", 111, "summer", "temperature"),
    ], 
)

def test_wrong_input(weather, temperature, season, expected_message):
    generator = make_generator(tshirt,jeans)

    with pytest.raises(ValueError, match=expected_message):
        generator.generate(weather, temperature, season)

@pytest.mark.parametrize(
    "items, weather, missing_category",
    [
        ((tshirt, jeans), "rainy", "Jacket"),
        ((), "sunny", "Top"),
    ],
)

def test_outfit_failed_listener_called(items, weather, missing_category):
    listener = RecordingListener()
    generator = make_generator(*items)
    generator.add_outfit_listener(listener)

    outfit = generator.generate(weather, 75, "summer")

    assert outfit is None
    assert listener.ready == []
    assert len(listener.failed) == 1
    assert missing_category in listener.failed[0]


# tests new functions added for GUI
def test_remove_item_from_closet():
    closet = Closet()
    closet.add_item(tshirt)
    closet.add_item(jeans)

    assert len(closet.get_items()) == 2
    closet.remove_item(tshirt)

    assert len(closet.get_items()) == 1
    assert jeans in closet.get_items()

def test_clear_closet():
    closet = Closet()
    closet.add_item(tshirt)
    closet.add_item(jeans)

    assert len(closet.get_items()) == 2
    closet.clear()

    assert len(closet.get_items()) == 0