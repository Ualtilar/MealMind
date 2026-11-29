import random
import streamlit as st
from supermarkets import compare_supermarkets, rank_supermarkets
from recipe_ingredients import RECIPE_INGREDIENTS
from ingredient_units import (
    INGREDIENT_UNITS,
    UNIT_OPTIONS,
    PACKAGE_SIZES,
)
from pantry_save import load_pantry, save_pantry
from ingredient_units import convert_from_base, convert_to_base

# --------------------------------------------------
# 1. PAGE CONFIGURATION AND DESIGN
# --------------------------------------------------

st.set_page_config(
    page_title="MealMind | Eat Well, Spend Smarter",
    page_icon="🥗",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

    .stApp {
        background: #F7F8F4;
        color: #24382D;
        font-family: 'DM Sans', sans-serif;
    }

    h1, h2, h3 {
        font-family: 'Manrope', sans-serif;
        color: #204B36;
        letter-spacing: -0.6px;
    }

    [data-testid="stSidebar"] {
        background: #EEF3EA;
        border-right: 1px solid #DFE8DC;
    }

    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: #204B36;
    }

    .brand {
        font-family: 'Manrope', sans-serif;
        font-size: 2.25rem;
        font-weight: 800;
        color: #204B36;
        letter-spacing: -1.5px;
        margin-bottom: 0;
    }

    .tagline {
        color: #728276;
        font-size: 1rem;
        margin-top: 0;
    }

    .eyebrow {
        color: #43845D;
        font-size: 0.75rem;
        font-weight: 700;
        letter-spacing: 2px;
        text-transform: uppercase;
    }

    .hero {
        background: linear-gradient(120deg, #E7F1E5, #F5F1E4);
        border: 1px solid #DFE8D8;
        border-radius: 22px;
        padding: 28px 30px;
        margin: 8px 0 24px 0;
    }

    .hero h2 {
        font-size: 2rem;
        margin: 5px 0;
    }

    .hero p {
        color: #607365;
        font-size: 1rem;
        margin-bottom: 0;
    }

    div[data-testid="stMetric"] {
        background: #FFFFFF;
        border: 1px solid #E5EAE1;
        border-radius: 15px;
        padding: 16px;
    }

    div[data-testid="stMetricLabel"] {
        color: #708073;
    }

    div[data-testid="stMetricValue"] {
        color: #204B36;
        font-family: 'Manrope', sans-serif;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: #FFFFFF;
        border: 1px solid #E4EAE1;
        border-radius: 16px;
    }

    div.stButton > button,
    div.stDownloadButton > button {
        background: #287A50;
        color: #FFFFFF;
        border: 1px solid #287A50;
        border-radius: 10px;
        font-weight: 600;
        min-height: 42px;
        transition: 0.2s ease;
    }

    div.stButton > button:hover,
    div.stDownloadButton > button:hover {
        background: #1E603D;
        color: white;
        border-color: #1E603D;
    }

    div[data-testid="stExpander"] {
        background: #FFFFFF;
        border: 1px solid #E4EAE1;
        border-radius: 12px;
    }

    div[data-testid="stCheckbox"] label {
        color: #354D3C;
    }

    hr {
        border-color: #E1E8DE;
    }

    .meal-category {
        color: #43845D;
        font-size: 0.75rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    .meal-description {
        color: #718075;
        font-size: 0.9rem;
    }

    .footer {
        color: #879487;
        font-size: 0.8rem;
        text-align: center;
        padding: 24px 0 12px 0;
    }

    #MainMenu, footer {
        visibility: hidden;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# 2. MEAL DATABASE
# Illustrative estimates for one serving
# --------------------------------------------------

meals = [
    {
        "name": "Chicken and Rice",
        "cuisine": "Mediterranean",
        "cost": 3.50,
        "calories": 550,
        "protein": 40,
        "prep_time": 25,
        "ingredients": {
            "Chicken breast": "150 g",
            "Rice": "75 g dry",
            "Olive oil": "1 tsp",
            "Tomato": "1",
            "Garlic": "1 clove",
        },
        "instructions": [
            "Cook the rice according to its package instructions.",
            "Cut the chicken into small pieces and season to taste.",
            "Cook the chicken in olive oil until fully cooked.",
            "Serve with rice, chopped tomato, and garlic.",
        ],
    },
    {
        "name": "Turkish Lentil Soup",
        "cuisine": "Turkish",
        "cost": 2.00,
        "calories": 350,
        "protein": 18,
        "prep_time": 30,
        "ingredients": {
            "Red lentils": "100 g",
            "Onion": "1/2",
            "Carrot": "1",
            "Olive oil": "1 tsp",
            "Vegetable broth": "400 ml",
        },
        "instructions": [
            "Rinse the lentils.",
            "Chop the onion and carrot.",
            "Cook the vegetables in olive oil for a few minutes.",
            "Add the lentils and broth, then simmer until tender.",
            "Blend if desired and season to taste.",
        ],
    },
    {
        "name": "Tomato Pasta",
        "cuisine": "Italian",
        "cost": 2.50,
        "calories": 450,
        "protein": 15,
        "prep_time": 20,
        "ingredients": {
            "Pasta": "100 g dry",
            "Tomato": "2",
            "Garlic": "1 clove",
            "Olive oil": "1 tsp",
            "Parmesan": "15 g",
        },
        "instructions": [
            "Cook the pasta according to its package instructions.",
            "Chop the tomatoes and garlic.",
            "Cook the tomatoes and garlic in olive oil until softened.",
            "Mix the sauce with the drained pasta.",
            "Finish with Parmesan.",
        ],
    },
    {
        "name": "Egg Fried Rice",
        "cuisine": "Asian",
        "cost": 2.25,
        "calories": 400,
        "protein": 16,
        "prep_time": 15,
        "ingredients": {
            "Rice": "150 g cooked",
            "Eggs": "2",
            "Carrot": "1/2",
            "Soy sauce": "1 tbsp",
            "Cooking oil": "1 tsp",
        },
        "instructions": [
            "Use previously cooked, safely refrigerated rice.",
            "Dice the carrot and scramble the eggs in a pan.",
            "Add the carrot and cook until tender.",
            "Add the rice and soy sauce, then stir-fry until hot.",
        ],
    },
    {
        "name": "Chicken Wrap",
        "cuisine": "Mediterranean",
        "cost": 3.00,
        "calories": 480,
        "protein": 32,
        "prep_time": 15,
        "ingredients": {
            "Chicken breast": "120 g",
            "Tortilla": "1",
            "Lettuce": "2 leaves",
            "Tomato": "1",
            "Yogurt": "2 tbsp",
        },
        "instructions": [
            "Cut and season the chicken.",
            "Cook the chicken thoroughly in a pan.",
            "Slice the tomato and prepare the lettuce.",
            "Spread yogurt on the tortilla.",
            "Add the chicken and vegetables, then roll the wrap.",
        ],
    },
]


# --------------------------------------------------
# SMART WEEKLY PLANNER
# --------------------------------------------------

import random



def build_weekly_plan(meals, weekly_budget, meals_per_day):
    """Build a weekly meal plan that balances cost, nutrition,
    preparation time, variety, and ingredient reuse."""

    total_slots = 7 * meals_per_day

    if not meals:
        return [], "No meals are available."

    cheapest_cost = min(meal["cost"] for meal in meals)
    minimum_cost = total_slots * cheapest_cost

    if weekly_budget < minimum_cost:
        return [], (
            f"Your budget is too low for {total_slots} servings. "
            f"The minimum estimated cost is ${minimum_cost:.2f}."
        )

    plan = []
    counts = {meal["name"]: 0 for meal in meals}
    remaining_budget = weekly_budget

    # Track ingredients used by previously selected meals.
    used_ingredients = set()

    for slot in range(total_slots):
        slots_remaining = total_slots - slot - 1

        candidates = [
            meal for meal in meals
            if meal["cost"] <= remaining_budget
            and remaining_budget - meal["cost"]
            >= slots_remaining * cheapest_cost
        ]

        if not candidates:
            return [], "Couldn't build a plan within this budget."

        max_cost = max(meal["cost"] for meal in meals) or 1
        max_protein = max(meal["protein"] for meal in meals) or 1
        max_prep = max(meal["prep_time"] for meal in meals) or 1

        def score(meal):
            cost_score = 1 - meal["cost"] / max_cost
            protein_score = meal["protein"] / max_protein
            speed_score = 1 - meal["prep_time"] / max_prep

            # Get this recipe's structured ingredients.
            ingredients = set(
                RECIPE_INGREDIENTS.get(meal["name"], {}).keys()
            )

            # Reward meals that reuse ingredients already planned.
            if ingredients:
                reuse_score = (
                    len(ingredients & used_ingredients)
                    / len(ingredients)
                )
            else:
                reuse_score = 0

            repetition_penalty = counts[meal["name"]] * 0.35

            return (
                0.35 * cost_score
                + 0.28 * protein_score
                + 0.12 * speed_score
                + 0.20 * reuse_score
                - repetition_penalty
                + random.random() * 0.08
            )

        chosen = max(candidates, key=score)

        plan.append({
            "day_index": slot // meals_per_day,
            "slot_index": slot % meals_per_day,
            "meal_name": chosen["name"],
        })

        remaining_budget -= chosen["cost"]
        counts[chosen["name"]] += 1

        # Record ingredients so later meals can reuse them.
        used_ingredients.update(
            RECIPE_INGREDIENTS.get(chosen["name"], {}).keys()
        )

    return plan, None


st.divider()
st.markdown("### Weekly planning")

weekly_budget = st.number_input(
    "Total weekly meal budget ($)",
    min_value=1.0,
    max_value=500.0,
    value=70.0,
    step=5.0,
)

meal_frequency = st.selectbox(
    "Meals per day",
    ["2 meals", "3 meals", "Custom"],
    index=1,
)

if meal_frequency == "2 meals":
    meals_per_day = 2
elif meal_frequency == "3 meals":
    meals_per_day = 3
else:
    meals_per_day = st.number_input(
        "Number of meals per day",
        min_value=1,
        max_value=5,
        value=3,
        step=1,
    )

# --------------------------------------------------
# 3. SIDEBAR: USER PREFERENCES
# --------------------------------------------------

with st.sidebar:
    st.markdown(
        '<div class="brand">🥗 MealMind</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<p class="tagline">Eat well. Spend smarter.</p>',
        unsafe_allow_html=True,
    )

    st.divider()

    page = st.sidebar.radio(
        "NAVIGATION",
        [
            "🏠 Home",
            "📅 Weekly Schedule",
            "🛒 Grocery List",
            "🏪 Compare Supermarkets",
            "🥫 Pantry Inventory",
            "♡ Favorites",
        ],
        label_visibility="visible",
    )

    st.divider()



    st.markdown("### Your preferences")

    budget = st.slider(
        "Budget per meal",
        min_value=1.0,
        max_value=15.0,
        value=5.0,
        step=0.5,
        format="$%.2f",
    )

    cuisines = ["Any"] + sorted(
        {meal["cuisine"] for meal in meals}
    )

    cuisine = st.selectbox(
        "Cuisine",
        cuisines,
    )

    max_time = st.slider(
        "Maximum preparation time",
        min_value=10,
        max_value=60,
        value=30,
        step=5,
        format="%d min",
    )

    mode = st.selectbox(
        "Recommendation style",
        [
            "Balanced",
            "Budget Saver",
            "High Protein",
            "Quick & Easy",
        ],
    )

    number_to_show = st.selectbox(
        "Meals to display",
        [3, 5, "All"],
        index=1,
    )

    st.divider()

    st.markdown("### Our philosophy")
    st.write(
        "🌱 Better food choices, less waste, "
        "and smarter everyday spending."
    )


# --------------------------------------------------
# 4. FILTER AND RANK MEALS
# --------------------------------------------------

options = []

for meal in meals:
    matches_budget = meal["cost"] <= budget

    matches_cuisine = (
        cuisine == "Any"
        or meal["cuisine"] == cuisine
    )

    matches_time = meal["prep_time"] <= max_time

    if matches_budget and matches_cuisine and matches_time:
        options.append(meal)

if mode == "Budget Saver":
    options.sort(key=lambda meal: meal["cost"])

elif mode == "High Protein":
    options.sort(
        key=lambda meal: meal["protein"],
        reverse=True,
    )

elif mode == "Quick & Easy":
    options.sort(key=lambda meal: meal["prep_time"])

else:
    # A transparent starter ranking:
    # cost first, then protein, then preparation time.
    options.sort(
        key=lambda meal: (
            meal["cost"],
            -meal["protein"],
            meal["prep_time"],
        )
    )

if number_to_show == "All":
    selected_options = options
else:
    selected_options = options[:number_to_show]



# --------------------------------------------------
# WEEKLY SCHEDULE PAGE
# --------------------------------------------------

if page == "📅 Weekly Schedule":
    st.markdown(
        '<div class="eyebrow">YOUR WEEK, PLANNED</div>',
        unsafe_allow_html=True,
    )
    st.title("🗓️ Your weekly meal plan")
    st.write(
        "A flexible plan that balances your budget, "
        "protein, preparation time, and variety."
    )

    days = [
        "Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday"
    ]

    # Include preferences in the saved-plan signature.
    plan_settings = (
        weekly_budget,
        meals_per_day,
        tuple(meal["name"] for meal in meals),
    )

    if "weekly_plan" not in st.session_state:
        st.session_state.weekly_plan = []

    if "plan_settings" not in st.session_state:
        st.session_state.plan_settings = None

    settings_changed = (
        st.session_state.plan_settings != plan_settings
    )

    if settings_changed:
        st.session_state.weekly_plan = []

    if st.button(
        "✨ Generate my weekly plan",
        type="primary",
        use_container_width=True,
    ) or not st.session_state.weekly_plan:
        new_plan, error = build_weekly_plan(
            meals,
            weekly_budget,
            meals_per_day,
        )

        if error:
            st.warning(error)
            st.session_state.weekly_plan = []
            st.session_state.plan_settings = None
        else:
            st.session_state.weekly_plan = new_plan
            st.session_state.plan_settings = plan_settings
            st.rerun()

    plan = st.session_state.weekly_plan

    if plan and st.session_state.plan_settings == plan_settings:
        meal_lookup = {
            meal["name"]: meal for meal in meals
        }

        total_cost = sum(
            meal_lookup[item["meal_name"]]["cost"]
            for item in plan
        )

        total_protein = sum(
            meal_lookup[item["meal_name"]]["protein"]
            for item in plan
        )

        metric1, metric2, metric3 = st.columns(3)

        metric1.metric("Weekly cost", f"${total_cost:.2f}")
        metric2.metric(
            "Budget remaining",
            f"${weekly_budget - total_cost:.2f}",
        )
        metric3.metric("Planned servings", len(plan))

        st.progress(
            min(total_cost / weekly_budget, 1.0)
            if weekly_budget > 0 else 0
        )

        if total_cost > weekly_budget:
            st.error("The plan exceeds your weekly budget.")
        else:
            st.success("Your plan is within budget.")

        st.divider()

        for day_index, day in enumerate(days):
            daily_items = [
                item for item in plan
                if item["day_index"] == day_index
            ]

            with st.container(border=True):
                st.markdown(f"### {day}")

                columns = st.columns(len(daily_items))

                for column, item in zip(columns, daily_items):
                    current_meal = meal_lookup[item["meal_name"]]

                    with column:
                        st.markdown(
                            f"**Meal {item['slot_index'] + 1}**"
                        )
                        st.markdown(f"#### {current_meal['name']}")
                        st.caption(current_meal["cuisine"])
                        st.write(f"${current_meal['cost']:.2f}")
                        st.caption(
                            f"{current_meal['protein']} g protein"
                        )
                        st.caption(
                            f"{current_meal['prep_time']} min"
                        )

                        with st.expander("Recipe"):
                            for ingredient, quantity in (
                                current_meal["ingredients"].items()
                            ):
                                st.write(f"- {ingredient}: {quantity}")

                            for number, instruction in enumerate(
                                current_meal["instructions"],
                                start=1,
                            ):
                                st.write(
                                    f"{number}. {instruction}"
                                )

                        alternatives = [
                            meal["name"]
                            for meal in meals
                            if meal["name"] != item["meal_name"]
                        ]

                        if alternatives:
                            replacement = st.selectbox(
                                "Replace with",
                                alternatives,
                                key=(
                                    f"replace_{day_index}_"
                                    f"{item['slot_index']}"
                                ),
                            )

                            if st.button(
                                "Replace meal",
                                key=(
                                    f"replace_btn_{day_index}_"
                                    f"{item['slot_index']}"
                                ),
                            ):
                                item["meal_name"] = replacement

                                updated_cost = sum(
                                    meal_lookup[entry["meal_name"]]["cost"]
                                    for entry in plan
                                )

                                if updated_cost <= weekly_budget:
                                    st.session_state.weekly_plan = plan
                                    st.rerun()
                                else:
                                    st.warning(
                                        "That replacement exceeds "
                                        "your weekly budget."
                                    )

        st.divider()
        st.markdown("### Weekly summary")
        st.write(f"**Total cost:** ${total_cost:.2f}")
        st.write(f"**Total protein across planned servings:** "
                 f"{total_protein} g")
        st.caption(
            "Nutrition totals are estimates for the selected servings, "
            "not a daily nutrition assessment."
        )

# --------------------------------------------------
# 5. MAIN HEADER AND SUMMARY
# --------------------------------------------------
if page == "🏠 Home":
    st.markdown(
        '<div class="eyebrow">YOUR PERSONAL FOOD PLANNER</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="hero">
            <h2>Eat well. Live well.</h2>
            <p>
                Thoughtful meal choices that fit your budget,
                your taste, and your schedule.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    metric1, metric2, metric3 = st.columns(3)

    metric1.metric(
        "Matching meals",
        len(options),
        help="Meals matching all your current filters.",
    )

    metric2.metric(
        "Budget per meal",
        f"${budget:.2f}",
    )

    metric3.metric(
        "Prep time limit",
        f"{max_time} min",
    )

    st.write("")
    st.markdown("## Discover your meals")
    st.markdown(
        '<p class="meal-description">'
        'Explore recipes and save the ingredients you need.'
        '</p>',
        unsafe_allow_html=True,
    )


# --------------------------------------------------
# 6. MEAL CARDS AND RECIPE DETAILS
# --------------------------------------------------

if not selected_options:
    st.warning(
        "No meals match these preferences. "
        "Try increasing your budget or preparation time."
    )

else:
    selected_names = st.multiselect(
        "Choose meals for your grocery list",
        options=[meal["name"] for meal in selected_options],
        default=[meal["name"] for meal in selected_options],
        help="Select one or more meals to combine their ingredients.",
    )

    st.write("")

    columns = st.columns(2)

    for i, meal in enumerate(selected_options):
        with columns[i % 2]:
            with st.container(border=True):
                st.markdown(
                    f'<div class="meal-category">'
                    f'{meal["cuisine"]}</div>',
                    unsafe_allow_html=True,
                )

                st.markdown(f"### {meal['name']}")

                cost_col, protein_col = st.columns(2)

                cost_col.metric(
                    "Estimated cost",
                    f"${meal['cost']:.2f}",
                )

                protein_col.metric(
                    "Protein",
                    f"{meal['protein']} g",
                )

                info_col1, info_col2 = st.columns(2)

                info_col1.write(
                    f"🔥 {meal['calories']} calories"
                )
                info_col2.write(
                    f"⏱️ {meal['prep_time']} minutes"
                )

                with st.expander("View recipe"):
                    st.markdown("**Ingredients · 1 serving**")

                    for ingredient, quantity in meal[
                        "ingredients"
                    ].items():
                        st.write(f"- {ingredient}: {quantity}")

                    st.markdown("**Cooking instructions**")

                    for step, instruction in enumerate(
                        meal["instructions"],
                        start=1,
                    ):
                        st.write(f"{step}. {instruction}")




# --------------------------------------------------
# 7. COMBINED GROCERY LIST
# --------------------------------------------------


if page == "🛒 Grocery List":
    st.divider()
    st.markdown("## 🛒 Your grocery list")

    st.markdown(
        '<p class="meal-description">'
        'Everything you need for your selected recipes, '
        'organized in one place.'
        '</p>',
        unsafe_allow_html=True,
    )

    weekly_plan = st.session_state.get("weekly_plan", [])
    meal_lookup = {meal["name"]: meal for meal in meals}

    if weekly_plan:
        # Preserve repeated meals in the weekly plan.
        selected_meals = [
            meal_lookup[item["meal_name"]]
            for item in weekly_plan
            if item["meal_name"] in meal_lookup
        ]
    else:
        selected_meals = [
            meal for meal in meals
            if meal["name"] in selected_names
        ]

    if not selected_meals:
        st.info(
            "Generate a weekly meal plan or select at least "
            "one meal to build your grocery list."
        )

    else:
        # Aggregate numeric ingredient quantities across all servings.
        required_ingredients = {}

        for meal in selected_meals:
            ingredients = RECIPE_INGREDIENTS.get(meal["name"], {})

            for ingredient, quantity in ingredients.items():
                if (
                    isinstance(quantity, (int, float))
                    and not isinstance(quantity, bool)
                    and quantity > 0
                ):
                    required_ingredients[ingredient] = (
                        required_ingredients.get(ingredient, 0)
                        + quantity
                    )

        # Identify ingredients shared by different recipes.
        ingredient_usage = {}

        for meal in selected_meals:
            ingredients = RECIPE_INGREDIENTS.get(meal["name"], {})

            for ingredient, quantity in ingredients.items():
                if (
                    isinstance(quantity, (int, float))
                    and not isinstance(quantity, bool)
                    and quantity > 0
                ):
                    ingredient_usage.setdefault(
                        ingredient, set()
                    ).add(meal["name"])

        reusable_ingredients = {
            ingredient: recipe_names
            for ingredient, recipe_names in ingredient_usage.items()
            if len(recipe_names) >= 2
        }

        if reusable_ingredients:
            with st.container(border=True):
                st.markdown("### ♻️ Smart ingredient reuse")
                st.write(
                    "These ingredients appear in multiple recipes "
                    "in your plan."
                )

                for ingredient, recipe_names in sorted(
                    reusable_ingredients.items()
                ):
                    st.markdown(
                        f"**{ingredient.replace('_', ' ').title()}** "
                        f"— used in {len(recipe_names)} different recipes"
                    )

        # Load the saved pantry using the existing persistence module.
        if "pantry_inventory" not in st.session_state:
            st.session_state.pantry_inventory = load_pantry()

        pantry_inventory = st.session_state.pantry_inventory

        # Subtract pantry inventory. Both quantities use base units.
        grocery_list = {}
        leftovers_to_add={}

        for ingredient, required in required_ingredients.items():
            base_unit = INGREDIENT_UNITS.get(ingredient, "pieces")
            available = float(pantry_inventory.get(ingredient, 0))
            remaining = max(0.0, float(required) - available)

            if remaining > 0:
                display_unit = base_unit
                display_quantity = remaining

                if base_unit == "g" and remaining >= 1000:
                    display_quantity = convert_from_base(
                        remaining, "kg"
                    )
                    display_unit = "kg"
                elif base_unit == "ml" and remaining >= 1000:
                    display_quantity = convert_from_base(
                        remaining, "L"
                    )
                    display_unit = "L"

            package_sizes = PACKAGE_SIZES.get(ingredient, [])

            if package_sizes:
                # Choose the smallest package that covers the amount needed.
                suitable_sizes = [
                    size for size in package_sizes
                    if size >= remaining
                ]

                package_size = (
                    min(suitable_sizes)
                    if suitable_sizes
                    else max(package_sizes)
                )

                import math
                packages_needed = math.ceil(remaining / package_size)

                purchased_quantity = packages_needed * package_size
                leftover_quantity = purchased_quantity - remaining
                if leftover_quantity > 0.01:
                    leftovers_to_add[ingredient] = leftover_quantity

                grocery_list[ingredient] = (
                    f"{display_quantity:g} {display_unit} needed — "
                    f"buy {packages_needed} package(s)"
#                    + (
#                        f" ({leftover_quantity:g} {base_unit} left over)"
#                        if leftover_quantity > 0.01
#                        else ""
#                    )
                )
            else:
                grocery_list[ingredient] = (
                    f"{display_quantity:g} {display_unit}"
                )

        already_have = [
            ingredient
            for ingredient, required in required_ingredients.items()
            if required > 0
            and float(pantry_inventory.get(ingredient, 0)) >= required
        ]

        if not pantry_inventory:
            st.info(
                "Your pantry is empty. All required ingredients "
                "should appear in your shopping list."
            )
        elif already_have:
            st.success(
                "Already covered by your pantry: "
                + ", ".join(
                    ingredient.replace("_", " ").title()
                    for ingredient in already_have
                )
            )

        if not required_ingredients:
            st.warning(
                "No numeric ingredient quantities were found "
                "for the selected meals. Check your recipe data."
            )
        elif not grocery_list and pantry_inventory:
            st.success("Your pantry covers all required ingredients!")
        elif not grocery_list and not pantry_inventory:
            st.warning(
                "The shopping list is empty even though your pantry "
                "is empty. Check your recipe data."
            )

        # Calculate summary totals for all planned meal occurrences.
        total_cost = sum(meal["cost"] for meal in selected_meals)
        total_calories = sum(meal["calories"] for meal in selected_meals)
        total_protein = sum(meal["protein"] for meal in selected_meals)

        grocery_col, summary_col = st.columns([3, 1])

        with grocery_col:
            with st.container(border=True):
                st.markdown("### Shopping checklist")

                if grocery_list:
                    checked_items = []
                    grocery_columns = st.columns(2)
                    ingredients = list(grocery_list.items())
                    midpoint = (len(ingredients) + 1) // 2

                    for i, (ingredient, quantity_text) in enumerate(
                        ingredients
                    ):
                        column_index = 0 if i < midpoint else 1
                        display_name = ingredient.replace(
                            "_", " "
                        ).title()

                        with grocery_columns[column_index]:
                            checked = st.checkbox(
                                f"{display_name} — {quantity_text}",
                                key=f"grocery_{ingredient}",
                            )

                            if checked:
                                checked_items.append(ingredient)

                    st.caption(
                        f"{len(checked_items)} of "
                        f"{len(grocery_list)} ingredients checked."
                    )

                    grocery_text = (
                        "MEALMIND — SHOPPING LIST\n\n"
                        + "\n".join(
                            f"[ ] {ingredient.replace('_', ' ').title()}: "
                            f"{quantity}"
                            for ingredient, quantity in grocery_list.items()
                        )
                        + f"\n\nEstimated meal cost: ${total_cost:.2f}"
                    )

                    st.download_button(
                        "⬇️ Download grocery list",
                        data=grocery_text,
                        file_name="mealmind_grocery_list.txt",
                        mime="text/plain",
                        use_container_width=True,
                    )
                else:
                    st.write("No ingredients need to be purchased.")

        with summary_col:
            with st.container(border=True):
                st.markdown("### Your selection")
                st.metric("Planned servings", len(selected_meals))
                st.metric("Estimated cost", f"${total_cost:.2f}")
                st.metric("Combined protein", f"{total_protein} g")
                st.metric("Combined calories", total_calories)

                st.caption(
                    "Nutrition totals describe the selected servings, "
                    "not a full day's nutritional intake."
                )
                st.divider()
                st.subheader("🥫 Add leftovers to your pantry")

                st.write(
                    "After purchasing your groceries, confirm below "
                    "to save the extra package quantities to your pantry."
                )

                if st.button("✅ I've purchased these groceries"):
                    from pantry_storage import save_pantry

                    if "pantry_inventory" not in st.session_state:
                        st.session_state.pantry_inventory = {}

                    pantry = st.session_state.pantry_inventory

                    for ingredient, quantity in leftovers_to_add.items():
                        pantry[ingredient] = (
                            pantry.get(ingredient, 0) + quantity
                        )

                    save_pantry(pantry)
                    st.success("Your grocery leftovers have been added to your pantry!")
# --------------------------------------------------
# 8. SUPERMARKET COMPARISON
# --------------------------------------------------

if page == "🏪 Compare Supermarkets":

    st.divider()
    st.markdown("## 🏪 Compare Supermarkets")

    st.markdown(
        '<p class="meal-description">'
        'Compare estimated grocery costs, store distances, '
        'and travel times to find the best shopping option.'
        '</p>',
        unsafe_allow_html=True,
    )

    st.info(
        "Prices and distances are illustrative sample data, "
        "not live supermarket prices or verified distances."
    )

    available_recipes = [
        name for name in RECIPE_INGREDIENTS
        if name in {meal["name"] for meal in meals}
    ]

    if not available_recipes:
        st.warning(
            "No matching recipes were found. Check that recipe names "
            "match those in recipe_ingredients.py."
        )

    else:
        selected_recipes = st.multiselect(
            "Which recipes are you shopping for?",
            options=available_recipes,
            default=available_recipes[:1],
        )

        servings = st.number_input(
            "Servings per selected recipe",
            min_value=1,
            max_value=20,
            value=1,
            step=1,
        )

        if not selected_recipes:
            st.info("Select at least one recipe to compare prices.")

        else:
            # Build one combined shopping list.
            shopping_list = {}

            for recipe_name in selected_recipes:
                ingredients = RECIPE_INGREDIENTS[recipe_name]

                for ingredient_id, quantity in ingredients.items():
                    shopping_list[ingredient_id] = (
                        shopping_list.get(ingredient_id, 0)
                        + quantity * servings
                    )

            # Subtract ingredients already available in the pantry.
            import pantry

            pantry_inventory = st.session_state.get(
                "pantry_inventory", {}
            )

            required_ingredients = shopping_list.copy()

            shopping_list = pantry.calculate_remaining_ingredients(
                required_ingredients,
                pantry_inventory,
            )

            st.subheader("Your smart shopping list")

            if shopping_list:
                for ingredient, quantity in shopping_list.items():
                    unit = INGREDIENT_UNITS.get(ingredient, "units")

                    st.write(
                        f"- {ingredient.replace('_', ' ').title()}: "
                        f"{quantity:g} {unit}"
                    )
            else:
                st.success(
                    "You already have everything needed for these recipes!"
                )

            # Choose how much travel distance matters.
            travel_value = st.slider(
                "How much should travel distance matter?",
                min_value=0.0,
                max_value=3.0,
                value=1.0,
                step=0.25,
                help=(
                    "Estimated dollar value per mile traveled. "
                    "This affects the ranking, not the checkout bill."
                ),
            )
            ranking_preference = st.selectbox(
                "How should we rank supermarkets?",
                [
                    "Best overall value",
                    "Lowest grocery price",
                    "Shortest distance",
                ],
            )

            # Calculate checkout costs.
            comparisons = compare_supermarkets(shopping_list)

            if not comparisons:
                st.warning("No supermarket price results were returned.")

            else:
                if ranking_preference == "Lowest grocery price":
                    ranked_comparisons = sorted(
                        comparisons,
                        key=lambda result: result["total_cost"],
                    )

                elif ranking_preference == "Shortest distance":
                    ranked_comparisons = sorted(
                        comparisons,
                        key=lambda result: result["distance_miles"],
                    )

                else:
                    ranked_comparisons = rank_supermarkets(
                        comparisons,
                        travel_value_per_mile=travel_value,
                    )

                recommended = ranked_comparisons[0]
                cheapest = min(
                    comparisons,
                    key=lambda result: result["total_cost"],
                )

                st.subheader("Your supermarket recommendation")
                st.write(
                    f"**{recommended['supermarket']}** is your top choice "
                    f"for: {ranking_preference.lower()}."
                )
                st.write(
                    f"Checkout total: ${recommended['total_cost']:.2f}"
                )

                metric_columns = st.columns(3)

                for column, result in zip(
                    metric_columns,
                    ranked_comparisons,
                ):
                    with column:
                        is_recommended = (
                            result["supermarket"]
                            == recommended["supermarket"]
                        )

                        is_cheapest = (
                            result["supermarket"]
                            == cheapest["supermarket"]
                        )

                        with st.container(border=True):
                            if is_recommended and is_cheapest:
                                st.markdown("### 🏆 Recommended & cheapest")
                            elif is_recommended:
                                st.markdown("### 🏆 Recommended")
                            elif is_cheapest:
                                st.markdown("### 💰 Lowest checkout price")
                            else:
                                st.markdown("### 🛒 Supermarket")

                            st.subheader(result["supermarket"])

                            st.metric(
                                "Estimated checkout",
                                f"${result['total_cost']:.2f}",
                            )

                            st.caption(
                                f"📍 {result['distance_miles']} miles away"
                            )

                            st.caption(
                                f"🚶 Approx. "
                                f"{result['travel_time_minutes']} minutes"
                            )

                            # Use .get() to avoid a KeyError if a
                            # ranking field is missing.
                            if "travel_cost" in result:
                                st.caption(
                                    "Estimated travel penalty: "
                                    f"${result['travel_cost']:.2f}"
                                )

                            if "overall_score" in result:
                                st.caption(
                                    f"Overall score: "
                                    f"${result['overall_score']:.2f}"
                                )

                            if not is_cheapest:
                                difference = (
                                    result["total_cost"]
                                    - cheapest["total_cost"]
                                )

                                st.caption(
                                    f"${difference:.2f} more than "
                                    f"{cheapest['supermarket']} "
                                    "at checkout"
                                )


# --------------------------------------------------
# PANTRY INVENTORY
# --------------------------------------------------


# --------------------------------------------------
# PANTRY INVENTORY
# --------------------------------------------------

if page == "🥫 Pantry Inventory":
    st.title("🥫 Pantry Inventory")
    st.write(
        "Track what you already have at home "
        "to reduce unnecessary grocery purchases."
    )

    if "pantry_inventory" not in st.session_state:
        st.session_state.pantry_inventory = load_pantry()

    ingredient_ids = sorted({
        ingredient
        for recipe in RECIPE_INGREDIENTS.values()
        for ingredient in recipe
    })

    st.subheader("What do you already have?")

    for ingredient in ingredient_ids:
        base_unit = INGREDIENT_UNITS.get(ingredient, "pieces")
        unit_options = UNIT_OPTIONS.get(base_unit, [base_unit])

        col1, col2 = st.columns([2, 1])

        with col1:
            st.write(
                ingredient.replace("_", " ").title()
            )

            selected_unit = st.selectbox(
                "Unit",
                options=unit_options,
                index=unit_options.index(base_unit),
                key=f"pantry_unit_{ingredient}",
            )

        # Inventory is always stored in base units.
        base_quantity = st.session_state.pantry_inventory.get(
            ingredient, 0.0
        )

        display_quantity = convert_from_base(
            base_quantity,
            selected_unit,
        )

        with col2:
            quantity = st.number_input(
                f"Quantity ({selected_unit})",
                min_value=0.0,
                value=float(display_quantity),
                step=1.0,
                key=f"pantry_quantity_{ingredient}_{selected_unit}",
            )

        quantity_in_base = convert_to_base(
            quantity,
            selected_unit,
        )

        if quantity_in_base > 0:
            st.session_state.pantry_inventory[ingredient] = (
                quantity_in_base
            )
        else:
            st.session_state.pantry_inventory.pop(
                ingredient, None
            )
    save_pantry(st.session_state.pantry_inventory)

    st.success(
        f"{len(st.session_state.pantry_inventory)} "
        "ingredients currently in your pantry."
    )

# --------------------------------------------------
# 8. FOOTER
# --------------------------------------------------

st.markdown(
    """
    <div class="footer">
        <strong>MealMind</strong> · Eat well. Spend smarter.
        <br>
        Prototype estimates only. Prices and nutrition
        are illustrative and may vary.
    </div>
    """,
    unsafe_allow_html=True,
)
