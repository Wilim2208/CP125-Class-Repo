def get_tanks_to_refill(levels, capacity):
    refill = []
    for items in range(len(levels)):
        if levels[items] < (capacity / 4):
            refill.append(items)
    return refill
        
