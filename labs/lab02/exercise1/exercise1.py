import math

def time_to_minutes(hour,minutes):
    total = hour * 60 + minutes
    return total

def calculate_parking_fee(total):
    if total <= 15:
        fee = 0
    else:
        extra_hours = math.ceil((total - 60) / 60)
        fee = 3 + extra_hours * 2
        if fee > 20:
            fee = 20
    return fee