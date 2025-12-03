# Fitness function
import data


def calculate_fitness(schedule):
    total_fitness = 0.0
    
    # Calculate fitness for each activity
    for activity, (room, time, facilitator) in schedule.items():
        activity_fitness = calculate_activity_fitness(
            activity, room, time, facilitator, schedule
        )
        total_fitness += activity_fitness
    
    return total_fitness


def calculate_activity_fitness(activity, room, time, facilitator, full_schedule):
    fitness = 0.0
    activity_data = data.ACTIVITIES[activity]
    enrollment = activity_data["enrollment"]
    room_capacity = data.ROOMS[room]
    
    # Check for room conflicts (same room, same time)
    for other_activity, (other_room, other_time, _) in full_schedule.items():
        if activity != other_activity and room == other_room and time == other_time:
            fitness -= 0.5
    
    # Room size constraints
    if room_capacity < enrollment:
        fitness -= 0.5
    elif room_capacity > 1.5 * enrollment:
        if room_capacity > 3 * enrollment:
            fitness -= 0.4
        else:
            fitness -= 0.2
    else:
        fitness += 0.3
    
    # Facilitator preferences
    if facilitator in activity_data["preferred_facilitators"]:
        fitness += 0.5
    elif facilitator in activity_data["other_facilitators"]:
        fitness += 0.2
    else:
        fitness -= 0.1
    
    facilitator_activities = [
        (act, (r, t, f))
        for act, (r, t, f) in full_schedule.items()
        if f == facilitator
    ]
    
    # Checks if facilitator is scheduled for only 1 activity in this time slot
    same_time_count = sum(1 for _, (_, t, _) in facilitator_activities if t == time)
    if same_time_count == 1:
        fitness += 0.2
    elif same_time_count > 1:
        fitness -= 0.2
    

    total_load = len(facilitator_activities)
    if total_load > 4:
        fitness -= 0.5
    elif total_load < 3:
        # Exception: Tyler can have < 2 activities without penalty
        if facilitator == "Tyler" and total_load < 2:
            pass  # No penalty
        else:
            fitness -= 0.4
    

    if activity == "SLA101A" or activity == "SLA101B":
        other_section = "SLA101B" if activity == "SLA101A" else "SLA101A"
        if other_section in full_schedule:
            other_time = full_schedule[other_section][1]
            if data.are_more_than_4_hours_apart(time, other_time):
                fitness += 0.5
            elif time == other_time:
                fitness -= 0.5
    
    if activity == "SLA191A" or activity == "SLA191B":
        other_section = "SLA191B" if activity == "SLA191A" else "SLA191A"
        if other_section in full_schedule:
            other_time = full_schedule[other_section][1]
            if data.are_more_than_4_hours_apart(time, other_time):
                fitness += 0.5
            elif time == other_time:
                fitness -= 0.5
    
    if "SLA191" in activity:
        for other_activity, (other_room, other_time, other_facilitator) in full_schedule.items():
            if "SLA101" in other_activity and facilitator == other_facilitator:
                if data.are_consecutive(time, other_time):
                    fitness += 0.5
                    # Check room locations
                    if (data.is_roman_or_beach(room) and not data.is_roman_or_beach(other_room)) or \
                       (data.is_roman_or_beach(other_room) and not data.is_roman_or_beach(room)):
                        fitness -= 0.4
                elif data.are_one_hour_apart(time, other_time):
                    fitness += 0.25
                elif time == other_time:
                    fitness -= 0.25
    
    # General rule: Any facilitator scheduled for consecutive time slots
    for other_activity, (other_room, other_time, other_facilitator) in full_schedule.items():
        if activity != other_activity and facilitator == other_facilitator:
            if data.are_consecutive(time, other_time):
                # Only add bonus if not already counted in SLA 191/101 interactions
                # (to avoid double-counting)
                if not (("SLA191" in activity and "SLA101" in other_activity) or 
                        ("SLA101" in activity and "SLA191" in other_activity)):
                    fitness += 0.5
                    # Check room locations - penalty if one is in Roman/Beach and other isn't
                    if (data.is_roman_or_beach(room) and not data.is_roman_or_beach(other_room)) or \
                       (data.is_roman_or_beach(other_room) and not data.is_roman_or_beach(room)):
                        fitness -= 0.4
    
    return fitness

