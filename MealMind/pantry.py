
def calculate_remaining_ingredients(
    required_ingredients: dict,
    pantry_inventory: dict,
) -> dict:
    """Subtract available pantry quantities from requirements."""
    remaining = {}

    for ingredient, required_quantity in required_ingredients.items():
        available_quantity = pantry_inventory.get(ingredient, 0)
        needed_quantity = max(
            0,
            required_quantity - available_quantity,
        )

        if needed_quantity > 0:
            remaining[ingredient] = needed_quantity

    return remaining


def calculate_pantry_usage(
    required_ingredients: dict,
    pantry_inventory: dict,
) -> dict:
    """Calculate the amount supplied by the pantry."""
    used = {}

    for ingredient, required_quantity in required_ingredients.items():
        available_quantity = pantry_inventory.get(ingredient, 0)
        quantity_used = min(
            required_quantity,
            available_quantity,
        )

        if quantity_used > 0:
            used[ingredient] = quantity_used

    return used
