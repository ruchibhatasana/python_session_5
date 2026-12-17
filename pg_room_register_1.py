
rooms = {
    "R101": {
        "occupant": "Priya",
        "rent": 5000,
        "sharing": 2
    },
    "R102": {
        "occupant": None,
        "rent": 6000,
        "sharing": 2
    },
    "R103": {
        "occupant": "Riya",
        "rent": 4500,
        "sharing": 3
    },
    "R104": {
        "occupant": "Neha",
        "rent": 8000,
        "sharing": 1
    },
    "R105": {
        "occupant": None,
        "rent": 7000,
        "sharing": 2
    },
    "R106": {
        "occupant": "Asha",
        "rent": 9000,
        "sharing": 1
    }
}

print("===== PG ROOM REGISTER =====")

for room, details in rooms.items():
    occupant = details["occupant"]

    if occupant == None:
        occupant = "Vacant"

    print(f"Room: {room} | Occupant: {occupant} | Rent: ₹{details['rent']}")
