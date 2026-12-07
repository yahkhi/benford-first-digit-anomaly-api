def first_digit(value):
    for char in str(abs(value)):
        if char.isdigit() and char != "0":
            return int(char)
    return None