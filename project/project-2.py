#PROJECT #2 - RANDOM PASSWORD GENRATOR

import random
import string

def gernarate_password():
    length = int(input("enter the desired password length: ").strip())
    include_uppercase = input("include uppercase letters? (yes/no): ").strip().lower()
    include_special = input("include special characters? (yes/no): ").strip().lower()
    include_digits = input("include digits? (yes/no): ").strip().lower()
    
    if length < 4:
        print("password lenth must be at lest 4 characters.")
        return
    
    lower = string .ascii_lowercase
    uppercase = string.ascii_uppercase if include_uppercase == "yes" else ""
    special = string.punctuation if include_special == "yes" else ""
    digits = string.digits if include_digits == "yes" else ""
    all_characters = lower + uppercase + special + digits
    print(all_characters)
    
gernarate_password()