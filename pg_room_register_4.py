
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

room = input("Enter room number: ").upper()

if room in rooms:

    details = rooms[room]
    occupant = details["occupant"]

    if occupant == None:
        print("Occupant: Vacant")

    else:
        meals = details["meals"]

        daily_meal_cost = 0

        if meals["breakfast"]:
            daily_meal_cost += 30

        if meals["lunch"]:
            daily_meal_cost += 60

        if meals["dinner"]:
            daily_meal_cost += 60

        monthly_meal_cost = daily_meal_cost * 30

        total_bill = details["rent"] + monthly_meal_cost

        print("Occupant:", occupant)
        print("Monthly Bill: ₹", total_bill)

else:
    print("Room not found")


# TEST OUTPUTS

# Test 1:
# Enter room number: R102
# Occupant: Vacant

# Test 2:
# Enter room number: R103
# Occupant: Meera
# Monthly Bill: ₹ 9000

# Test 3:
# Enter room number: R999
# Room not found
