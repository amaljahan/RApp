

def is_case_sensitive(password):
    # Define a case-sensitive string
    case_sensitive_string = "aBcDeF"

    # Check if the password matches the case-sensitive string
    if password == case_sensitive_string:
        return True
    else:
        return False


# Example usage
password = input("Enter password: ")
if is_case_sensitive(password):
    print("Password is case-sensitive.")
else:
    print("Password is not case-sensitive.")

