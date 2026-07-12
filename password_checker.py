password = input ("Enter your password:")
long_enough = len(password) >= 8
has_digit = any(char.isdigit() for char in password)
has_upper = any(char.isupper()for char in password)
has_symbol = any(not char.isalnum()for char in password)


score = sum([has_digit, has_symbol, has_upper])
if not long_enough:
    strength = "WEAK"
elif score== 3:
    strength = "STRONG"
elif score== 2:
    strength = "MEDIUM"
else:
    strength = "WEAK"
print ("Password Strength:", strength)  

common_passwords = ["password123", "ihateyou", "letmein"]
if password.lower() in common_passwords:
    print ("Warning!This is a commonly leaked password. Avoid using it!")
