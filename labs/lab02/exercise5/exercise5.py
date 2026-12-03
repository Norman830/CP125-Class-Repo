
def is_valid_multiple(amount):
    return amount > 0 and amount % 10 == 0
    """
    Checks if the amount is a multiple of RM10.
    """
    

def is_balance_sufficient(amount, balance):
    return balance >= amount
    """
    Checks if the balance is enough for the withdrawal.
    """
    

def process_withdrawal(amount, balance):
    if not is_valid_multiple(amount):
        return "Invalid Amount"
    elif not is_balance_sufficient(amount, balance):
        return "Insufficient Funds"
    else:
        return balance - amount
    """
    Processes the withdrawal.
    Returns the new balance if successful.
    Returns "Invalid Amount" if not a multiple of 10.
    Returns "Insufficient Funds" if balance is too low.
    """

