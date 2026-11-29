
"""
Ingredient unit definitions and conversion functions for MealMind.
"""

INGREDIENT_UNITS = {
    "chicken_breast": "g",
    "rice": "g",
    "olive_oil": "ml",
    "tomato": "pieces",
    "garlic": "cloves",
    "red_lentils": "g",
    "onion": "pieces",
    "carrot": "pieces",
    "vegetable_broth": "ml",
    "pasta": "g",
    "parmesan": "g",
    "eggs": "pieces",
    "soy_sauce": "ml",
    "cooking_oil": "ml",
    "tortilla": "pieces",
    "lettuce": "leaves",
    "yogurt": "g",
}

UNIT_OPTIONS = {
    "g": ["g", "kg", "oz", "lb"],
    "ml": ["ml", "L", "fl oz", "cups"],
    "pieces": ["pieces"],
    "cloves": ["cloves"],
    "leaves": ["leaves"],
}

# Conversion factors to base units:
# Weight -> grams; volume -> milliliters.
TO_BASE = {
    "g": 1.0,
    "kg": 1000.0,
    "oz": 28.349523125,
    "lb": 453.59237,
    "ml": 1.0,
    "L": 1000.0,
    "fl oz": 29.5735295625,
    "cups": 236.5882365,
    "pieces": 1.0,
    "cloves": 1.0,
    "leaves": 1.0,
}


def convert_to_base(quantity, unit):
    """Convert a selected-unit quantity to its base unit."""
    if unit not in TO_BASE:
        raise ValueError(f"Unsupported unit: {unit}")
    return float(quantity) * TO_BASE[unit]


def convert_from_base(quantity, unit):
    """Convert a base-unit quantity to the selected unit."""
    if unit not in TO_BASE:
        raise ValueError(f"Unsupported unit: {unit}")
    return float(quantity) / TO_BASE[unit]


# Typical supermarket package sizes, expressed in base units.
PACKAGE_SIZES = {
    "chicken_breast": [454, 907, 1000],  # grams
    "rice": [500, 1000, 2000],           # grams
    "olive_oil": [250, 500, 1000],       # milliliters
    "tomato": [4, 6, 10],                # tomatoes
    "garlic": [1, 3, 5],                 # cloves
    "red_lentils": [500, 1000, 2000],    # grams
    "onion": [3, 5, 10],                 # onions
    "carrot": [3, 5, 10],                # carrots
    "vegetable_broth": [500, 1000, 2000],# milliliters
    "pasta": [500, 1000, 2000],          # grams
    "parmesan": [100, 200, 500],         # grams
    "eggs": [6, 12, 18],                 # eggs
    "soy_sauce": [150, 250, 500],        # milliliters
    "cooking_oil": [250, 500, 1000],     # milliliters
    "tortilla": [6, 8, 10],              # tortillas
    "lettuce": [1, 2, 3],                # approximate units
    "yogurt": [150, 500, 1000],          # grams
}
