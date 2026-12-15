def count_above_average(marks):
    if len(marks) == 0:
        return 0
    average = sum(marks) / len(marks)
    total = 0
    for values in marks:
        if values > average:
            total += 1
    return total
    

