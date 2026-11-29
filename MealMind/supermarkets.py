import math


# ==================================================
# MEALMIND — SUPERMARKET DATABASE
# Version 2: Products, package sizes, and prices
# ==================================================

# IMPORTANT:
# All prices below are fictional sample data.
# They are for testing the program, not live prices.

SUPERMARKETS = [
    {
        "id": "aldi",
        "name": "ALDI",
        "distance_miles": 1.2,
        "travel_time_minutes": 8,
    },
    {
        "id": "jewel_osco",
        "name": "Jewel-Osco",
        "distance_miles": 0.5,
        "travel_time_minutes": 5,
    },
    {
        "id": "target",
        "name": "Target",
        "distance_miles": 1.8,
        "travel_time_minutes": 12,
    },
]


# ==================================================
# PRODUCT DATABASE
# ==================================================

# Each product has:
# - A consistent ingredient ID
# - A display name
# - A measurement unit
# - A package size
# - A sample price at each supermarket

PRODUCTS = {
    "chicken_breast": {
        "name": "Chicken breast",
        "unit": "g",
        "package_size": 500,
        "prices": {
            "aldi": 5.00,
            "jewel_osco": 6.50,
            "target": 6.00,
        },
    },

    "rice": {
        "name": "Rice",
        "unit": "g",
        "package_size": 1000,
        "prices": {
            "aldi": 2.50,
            "jewel_osco": 3.50,
            "target": 3.00,
        },
    },

    "tomato": {
        "name": "Tomatoes",
        "unit": "each",
        "package_size": 1,
        "prices": {
            "aldi": 0.89,
            "jewel_osco": 1.19,
            "target": 1.29,
        },
    },

    "garlic": {
        "name": "Garlic",
        "unit": "clove",
        "package_size": 10,
        "prices": {
            "aldi": 0.99,
            "jewel_osco": 1.49,
            "target": 1.29,
        },
    },

    "olive_oil": {
        "name": "Olive oil",
        "unit": "ml",
        "package_size": 500,
        "prices": {
            "aldi": 5.99,
            "jewel_osco": 8.49,
            "target": 7.49,
        },
    },

    "red_lentils": {
        "name": "Red lentils",
        "unit": "g",
        "package_size": 500,
        "prices": {
            "aldi": 1.99,
            "jewel_osco": 2.49,
            "target": 2.29,
        },
    },

    "onion": {
        "name": "Onion",
        "unit": "each",
        "package_size": 1,
        "prices": {
            "aldi": 0.79,
            "jewel_osco": 0.99,
            "target": 0.89,
        },
    },

    "carrot": {
        "name": "Carrots",
        "unit": "each",
        "package_size": 1,
        "prices": {
            "aldi": 0.25,
            "jewel_osco": 0.35,
            "target": 0.30,
        },
    },

    "vegetable_broth": {
        "name": "Vegetable broth",
        "unit": "ml",
        "package_size": 946,
        "prices": {
            "aldi": 1.79,
            "jewel_osco": 2.49,
            "target": 2.29,
        },
    },

    "pasta": {
        "name": "Pasta",
        "unit": "g",
        "package_size": 454,
        "prices": {
            "aldi": 1.29,
            "jewel_osco": 1.79,
            "target": 1.49,
        },
    },

    "parmesan": {
        "name": "Parmesan cheese",
        "unit": "g",
        "package_size": 100,
        "prices": {
            "aldi": 2.49,
            "jewel_osco": 3.49,
            "target": 2.99,
        },
    },

    "eggs": {
        "name": "Eggs",
        "unit": "each",
        "package_size": 12,
        "prices": {
            "aldi": 2.49,
            "jewel_osco": 3.49,
            "target": 2.99,
        },
    },

    "soy_sauce": {
        "name": "Soy sauce",
        "unit": "ml",
        "package_size": 500,
        "prices": {
            "aldi": 2.49,
            "jewel_osco": 3.49,
            "target": 2.99,
        },
    },

    "cooking_oil": {
        "name": "Cooking oil",
        "unit": "ml",
        "package_size": 500,
        "prices": {
            "aldi": 3.49,
            "jewel_osco": 4.49,
            "target": 3.99,
        },
    },

    "tortilla": {
        "name": "Tortillas",
        "unit": "each",
        "package_size": 8,
        "prices": {
            "aldi": 1.99,
            "jewel_osco": 2.49,
            "target": 2.29,
        },
    },

    "lettuce": {
        "name": "Lettuce",
        "unit": "leaf",
        "package_size": 12,
        "prices": {
            "aldi": 1.79,
            "jewel_osco": 2.29,
            "target": 1.99,
        },
    },

    "yogurt": {
        "name": "Plain yogurt",
        "unit": "g",
        "package_size": 500,
        "prices": {
            "aldi": 2.29,
            "jewel_osco": 2.99,
            "target": 2.49,
        },
    },
}


# ==================================================
# LOOKUP FUNCTIONS
# ==================================================

def get_supermarkets():
    """Return all available supermarkets."""
    return SUPERMARKETS


def find_supermarket(supermarket_id):
    """Find a supermarket using its ID."""

    for supermarket in SUPERMARKETS:
        if supermarket["id"] == supermarket_id:
            return supermarket

    return None


def get_product(ingredient_id):
    """Return product information for an ingredient."""
    return PRODUCTS.get(ingredient_id)


def get_price(supermarket_id, ingredient_id):
    """Return the sample package price at a particular store."""

    product = get_product(ingredient_id)

    if product is None:
        return None

    return product["prices"].get(supermarket_id)


# ==================================================
# SHOPPING COST CALCULATOR
# ==================================================

def calculate_shopping_cost(supermarket_id, shopping_list):
    """
    Calculate the cost of buying enough packages for a shopping list.

    Args:
        supermarket_id:
            Example: "aldi"

        shopping_list:
            A dictionary containing ingredient IDs and required amounts.

            Example:
            {
                "chicken_breast": 600,
                "rice": 300
            }

            Amounts must use the units specified in PRODUCTS.

    Returns:
        A dictionary containing the shopping breakdown and total cost.
    """

    supermarket = find_supermarket(supermarket_id)

    if supermarket is None:
        raise ValueError("Unknown supermarket ID.")

    items = []
    total_cost = 0

    for ingredient_id, required_amount in shopping_list.items():

        product = get_product(ingredient_id)

        if product is None:
            raise ValueError(
                f"Unknown ingredient: {ingredient_id}"
            )

        if (
            isinstance(required_amount, bool)
            or not isinstance(required_amount, (int, float))
            or not math.isfinite(required_amount)
            or required_amount < 0
        ):
            raise ValueError(
                f"Invalid quantity for {ingredient_id}."
            )

        if product["package_size"] <= 0:
            raise ValueError(
                f"Invalid package size for {ingredient_id}."
            )

        price = get_price(supermarket_id, ingredient_id)

        if price is None:
            raise ValueError(
                f"No price available for {ingredient_id} "
                f"at {supermarket['name']}."
            )

        packages_needed = math.ceil(
            required_amount / product["package_size"]
        )

        item_cost = packages_needed * price
        total_cost += item_cost

        items.append({
            "ingredient": product["name"],
            "required_amount": required_amount,
            "unit": product["unit"],
            "package_size": product["package_size"],
            "packages_needed": packages_needed,
            "package_price": price,
            "item_cost": round(item_cost, 2),
            "unused_amount": round(
                packages_needed * product["package_size"]
                - required_amount,
                2,
            ),
        })

    return {
        "supermarket": supermarket["name"],
        "distance_miles": supermarket["distance_miles"],
        "travel_time_minutes": supermarket["travel_time_minutes"],
        "items": items,
        "total_cost": round(total_cost, 2),
    }


# ==================================================
# COMPARE SUPERMARKETS
# ==================================================

def compare_supermarkets(shopping_list):
    """
    Calculate the shopping cost at every supermarket.

    Returns results sorted from cheapest to most expensive.
    """

    comparisons = []

    for supermarket in SUPERMARKETS:
        result = calculate_shopping_cost(
            supermarket["id"],
            shopping_list,
        )

        comparisons.append(result)

    return sorted(
        comparisons,
        key=lambda result: result["total_cost"],
    )



def rank_supermarkets(results, travel_value_per_mile=1.0):
    """
    Rank supermarkets by grocery cost and round-trip travel distance.
    """

    ranked_results = []

    for result in results:
        round_trip_miles = result["distance_miles"] * 2

        travel_cost = round_trip_miles * travel_value_per_mile

        overall_score = result["total_cost"] + travel_cost

        ranked_result = result.copy()
        ranked_result["round_trip_miles"] = round_trip_miles
        ranked_result["travel_cost"] = travel_cost
        ranked_result["overall_score"] = overall_score

        ranked_results.append(ranked_result)

    return sorted(
        ranked_results,
        key=lambda result: result["overall_score"],
    )

# ==================================================
# TEST THE DATABASE
# ==================================================

if __name__ == "__main__":

    example_shopping_list = {
        "chicken_breast": 600,
        "rice": 300,
        "tomato": 3,
    }

    print("MEALMIND SUPERMARKET COMPARISON")
    print("-" * 40)

    for result in compare_supermarkets(example_shopping_list):

        print(f"\n{result['supermarket']}")
        print(f"Distance: {result['distance_miles']} miles")
        print(f"Travel time: {result['travel_time_minutes']} minutes")
        print(f"Shopping total: ${result['total_cost']:.2f}")

        for item in result["items"]:
            print(
                f"  {item['ingredient']}: "
                f"{item['packages_needed']} package(s) "
                f"= ${item['item_cost']:.2f}"
            )
