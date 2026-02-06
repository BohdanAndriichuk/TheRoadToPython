def is_valid_password(password):
    if len(password) < 8:
        return False
    if not any(char.isnumeric() for char in password):
        return False
    if not any(char.isalpha() for char in password):
        return False
    return True

print(is_valid_password("is123456"))  # Output: True
print(is_valid_password("password"))  # Output: False
print(is_valid_password("Pass1234"))  # Output: True
