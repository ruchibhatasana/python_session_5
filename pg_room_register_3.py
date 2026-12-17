
rooms = {
    "R101": {
        "occupant": "Priya",
        "rent": 5000,
        "sharing": 2,
        "meals": {
            "breakfast": True,
            "lunch": True,
            "dinner": False
        }
    },
    "R102": {
        "occupant": None,
        "rent": 6000,
        "sharing": 2,
        "meals": {
            "breakfast": True,
            "lunch": False,
            "dinner": True
        }
    },
    "R103": {
        "occupant": "Meera",
        "rent": 4500,
        "sharing": 3,
        "meals": {
            "breakfast": True,
            "lunch": True,
            "dinner": True
        }
    },
    "R104": {
        "occupant": "Neha",
        "rent": 8800,
        "sharing": 1,
        "meals": {
            "breakfast": False,
            "lunch": True,
            "dinner": True
        }
    },
    "R105": {
        "occupant": None,
        "rent": 7000,
        "sharing": 2,
        "meals": {
            "breakfast": True,
            "lunch": True,
            "dinner": True
        }
    },
    "R106": {
        "occupant": "Asha",
        "rent": 9900,
        "sharing": 1,
        "meals": {
            "breakfast": True,
            "lunch": False,
            "dinner": True
        }
    }
}

print("========= PG MONTHLY BILL =========")

for room, details in rooms.items():

    if details["occupant"] != None:

        rent = details["rent"]
        meals = details["meals"]

        daily_meal_cost = 0

        if meals["breakfast"] == True:
            daily_meal_cost += 30

        if meals["lunch"] == True:
            daily_meal_cost += 60

        if meals["dinner"] == True:
            daily_meal_cost += 60

        monthly_meal_cost = daily_meal_cost * 30

        total_bill = rent + monthly_meal_cost

        print(
            f"Room: {room} | "
            f"Occupant: {details['occupant']} | "
            f"Rent: ₹{rent} | "
            f"Meal Charges: ₹{monthly_meal_cost} | "
            f"Total Bill: ₹{total_bill}"
        )
