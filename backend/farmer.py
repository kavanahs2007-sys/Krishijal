
ALLOWED_VILLAGES = [
    "Chamarajanagar",
    "Gundlupet",
    "Kollegal",
    "Yelandur",
    "Hanur"
]

ALLOWED_CROPS = [
    "Banana",
    "Ragi",
    "Sugarcane",
    "Coconut",
    "Tomato",
    "Paddy"
]

ALLOWED_SOILS = [
    "Red Soil",
    "Black Soil",
    "Sandy Soil",
    "Clay Soil",
    "Loamy Soil"
]


def validate_farmer(data):

    if not isinstance(data, dict):
        return False, "Invalid farmer information"

    name = data.get("name")
    village = data.get("village")
    crop = data.get("crop")
    soil = data.get("soil")

    if not all(
        isinstance(value, str)
        for value in [name, village, crop, soil]
    ):
        return False, "Farmer details must be text"

    name = name.strip()
    village = village.strip()
    crop = crop.strip()
    soil = soil.strip()

    if not all([name, village, crop, soil]):
        return False, "Please fill in all farmer details"

    if village not in ALLOWED_VILLAGES:
        return False, "Invalid village selected"

    if crop not in ALLOWED_CROPS:
        return False, "Invalid crop selected"

    if soil not in ALLOWED_SOILS:
        return False, "Invalid soil type selected"

    return True, {
        "name": name,
        "village": village,
        "crop": crop,
        "soil": soil
    }
