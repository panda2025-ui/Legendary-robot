
def validate_password(password):
    if len(password)<= 8:
        return False
    elif len(password)>= 8:
        return True
    #  initializes flags
    has_upper=False
    has_lower=False
    HAS_digit=False
    #  check each character
    for char in password:
        if char.isupper():
            has_upper=True
        elif char.islower():
            has_lower=True
        elif char.isdigit():
            has_digit=True
            # if all conditions are met
        if has_upper and has_lower and has_digit:
            return True
        # return true 
        return has_upper and has_lower and has_digit
print(validate_password("Hello 123"))
print(validate_password("hello"))
    
