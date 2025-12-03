# Facilitators
FACILITATORS = ["Lock", "Glen", "Banks", "Richards", "Shaw", "Singer", "Uther", "Tyler", "Numen", "Zeldin"]

# Time slots
TIME_SLOTS = ["10 AM", "11 AM", "12 PM", "1 PM", "2 PM", "3 PM"]

# Rooms with max seats
ROOMS = {
    "Beach 201": 18,
    "Beach 301": 25,
    "Frank 119": 95,
    "Loft 206": 55,
    "Loft 310": 48,
    "James 325": 110,
    "Roman 201": 40,
    "Roman 216": 80,
    "Slater 003": 32
}

# Activities with enrollment and facilitator preferences
ACTIVITIES = {
    "SLA101A": {
        "enrollment": 40,
        "preferred_facilitators": ["Glen", "Lock", "Banks"],
        "other_facilitators": ["Numen", "Richards", "Shaw", "Singer"]
    },
    "SLA101B": {
        "enrollment": 35,
        "preferred_facilitators": ["Glen", "Lock", "Banks"],
        "other_facilitators": ["Numen", "Richards", "Shaw", "Singer"]
    },
    "SLA191A": {
        "enrollment": 45,
        "preferred_facilitators": ["Glen", "Lock", "Banks"],
        "other_facilitators": ["Numen", "Richards", "Shaw", "Singer"]
    },
    "SLA191B": {
        "enrollment": 40,
        "preferred_facilitators": ["Glen", "Lock", "Banks"],
        "other_facilitators": ["Numen", "Richards", "Shaw", "Singer"]
    },
    "SLA201": {
        "enrollment": 60,
        "preferred_facilitators": ["Glen", "Banks", "Zeldin", "Lock", "Singer"],
        "other_facilitators": ["Richards", "Uther", "Shaw"]
    },
    "SLA291": {
        "enrollment": 50,
        "preferred_facilitators": ["Glen", "Banks", "Zeldin", "Lock", "Singer"],
        "other_facilitators": ["Richards", "Uther", "Shaw"]
    },
    "SLA303": {
        "enrollment": 25,
        "preferred_facilitators": ["Glen", "Zeldin"],
        "other_facilitators": ["Banks"]
    },
    "SLA304": {
        "enrollment": 20,
        "preferred_facilitators": ["Singer", "Uther"],
        "other_facilitators": ["Richards"]
    },
    "SLA394": {
        "enrollment": 15,
        "preferred_facilitators": ["Tyler", "Singer"],
        "other_facilitators": ["Richards", "Zeldin"]
    },
    "SLA449": {
        "enrollment": 30,
        "preferred_facilitators": ["Tyler", "Zeldin", "Uther"],
        "other_facilitators": ["Zeldin", "Shaw"]
    },
    "SLA451": {
        "enrollment": 90,
        "preferred_facilitators": ["Lock", "Banks", "Zeldin"],
        "other_facilitators": ["Tyler", "Singer", "Shaw", "Glen"]
    }
}

# Helper functions for time and room calculations
def get_time_index(time_slot):
    return TIME_SLOTS.index(time_slot)

def get_time_difference(time1, time2):
    idx1 = get_time_index(time1)
    idx2 = get_time_index(time2)
    return abs(idx1 - idx2)

def are_consecutive(time1, time2):
    return get_time_difference(time1, time2) == 1

def are_one_hour_apart(time1, time2):
    return get_time_difference(time1, time2) == 2

def are_more_than_4_hours_apart(time1, time2):
    return get_time_difference(time1, time2) > 4

def is_roman_or_beach(room):
    return room.startswith("Roman") or room.startswith("Beach")

