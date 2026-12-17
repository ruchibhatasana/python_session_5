
rooms = {
    "R101": {"occupant": "Priya", "rent": 5000, "sharing": 2},
    "R102": {"occupant": None, "rent": 6000, "sharing": 2},
    "R103": {"occupant": "Riya", "rent": 4500, "sharing": 3},
    "R104": {"occupant": "Neha", "rent": 8000, "sharing": 1},
    "R105": {"occupant": None, "rent": 7000, "sharing": 2},
    "R106": {"occupant": "Asha", "rent": 9000, "sharing": 1}
}

def display_rooms():
    for room, details in rooms.items():
        occupant = details["occupant"]

        if occupant == None:
            occupant = "Vacant"

        print(f"Room: {room} | Occupant: {occupant} | Rent: ₹{details['rent']}")

print("===== BEFORE UPDATES =====")
display_rooms()

for room, details in rooms.items():
    if details["sharing"] == 1:
        details["rent"] = round(details["rent"] * 1.10)

rooms["R103"]["occupant"] = "Meera"

rooms["R101"]["occupant"] = None

print("\n===== AFTER UPDATES =====")
display_rooms()
