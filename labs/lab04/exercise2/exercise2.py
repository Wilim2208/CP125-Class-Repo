def calculate_final_score(scores):
    if len(scores) < 3:
        return 0
    scores.remove(max(scores))
    scores.remove(min(scores))
    return sum(scores) / len(scores)
    
   