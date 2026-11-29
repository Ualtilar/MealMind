meals = [
    {
        "name": "Chicken and Rice",
        "cuisine": "Mediterranean",
        "cost": 3.50,
        "calories": 550,
        "protein": 40,
        "prep_time": 25
    },
    {
        "name": "Lentil Soup",
        "cuisine": "Turkish",
        "cost": 2.00,
        "calories": 350,
        "protein": 18,
        "prep_time": 30
    },
    {
        "name": "Pasta with Tomato Sauce",
        "cuisine": "Italian",
        "cost": 2.50,
        "calories": 450,
        "protein": 15,
        "prep_time": 20
    },
    {
        "name": "Egg Fried Rice",
        "cuisine": "Asian",
        "cost": 2.25,
        "calories": 400,
        "protein": 16,
        "prep_time": 15
    },
    {
        "name": "Chicken Wrap",
        "cuisine": "Mediterranean",
        "cost": 3.00,
        "calories": 480,
        "protein": 32,
        "prep_time": 15
    }
]


budget = float(input("What is your daily food budget in dollars? "))

print("\nMeals within your budget:\n")

for meal in meals:
    if meal["cost"] <= budget:
        print(
            f'{meal["name"]} - '
            f'${meal["cost"]:.2f} - '
            f'{meal["calories"]} calories'
        )


preferred_cuisine = input("What cuisine do you prefer? ").strip().lower()

print("\nYour recommended meals:\n")

for meal in meals:
    matches_cuisine = (
        meal["cuisine"].lower() == preferred_cuisine
    )

    if matches_cuisine and meal["cost"] <= budget:
        print(
            f'{meal["name"]} - '
            f'${meal["cost"]:.2f}'
        )





weekly_budget = float(input("Maximum budget per meal ($): "))

preferred_cuisine = input(
    "Preferred cuisine (or 'any'): "
).strip().lower()

print("\nChoose your recommendation mode:")
print("1. Budget Saver")
print("2. High Protein")
print("3. Quick & Easy")

mode = input("Enter 1, 2, or 3: ").strip()

options = []

for meal in meals:
    matches_budget = meal["cost"] <= weekly_budget

    matches_cuisine = (
        preferred_cuisine == "any"
        or meal["cuisine"].strip().lower() == preferred_cuisine
    )

    if matches_budget and matches_cuisine:
        options.append(meal)

if mode == "1":
    options.sort(key=lambda meal: meal["cost"])
elif mode == "2":
    options.sort(
        key=lambda meal: meal["protein"],
        reverse=True
    )
elif mode == "3":
    options.sort(key=lambda meal: meal["prep_time"])
else:
    print("Invalid mode. Please choose 1, 2, or 3.")
    options = []

# Keep your existing sorting logic above this point

# STEP 1: Ask how many recommendations to show
number_to_show = input(
    "\nHow many recommendations? Enter 3, 5, or all: "
).strip().lower()

# STEP 2: Select the recommendations
if number_to_show == "all":
    selected_options = options
elif number_to_show in ["3", "5"]: #make it available for all numbers
    selected_options = options[:int(number_to_show)]
else:
    print("Invalid choice. Showing all recommendations.")
    selected_options = options

# STEP 3: Display the recommendations
print("\n--- Your MealMind Recommendations ---")

if len(selected_options) == 0:
    print("No recommendations found.")
else:
    for meal in selected_options:
        print(
            f"\n{meal['name']} ({meal['cuisine']})"
            f"\nCost: ${meal['cost']:.2f}"
            f"\nCalories: {meal['calories']}"
            f"\nProtein: {meal['protein']} g"
            f"\nPreparation: {meal['prep_time']} minutes"
        )
