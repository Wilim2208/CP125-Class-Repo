def has_warming_trend(tempt):
    for i in range(len(tempt)-2):
        if len(tempt) >=3:
            if tempt[i] < tempt[i+1] and tempt[i+1] < tempt[i+2]:
                return True
    return False
