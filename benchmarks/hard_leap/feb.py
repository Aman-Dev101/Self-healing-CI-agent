from leap import is_leap

def days(y):
    return 29 if is_leap(y) else 28
