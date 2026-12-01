
def is_valid_multiple(amount):
    if (amount % 10) == 0:
        return True
    else:
        return False

def is_balance_sufficient(amount, balance):
    if amount > balance:
        return False
    else:
        return True

def process_withdrawal(amount, balance):
    if is_balance_sufficient(amount, balance):
        final =  balance - amount
        if is_valid_multiple(amount):
            return final
        else:
            return "Invalid Amount"
    else:
        return "Insufficient Funds"
