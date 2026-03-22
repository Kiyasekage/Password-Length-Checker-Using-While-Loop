print("Welcome to password scanner")
print("Criteria : >8 character & 3 attempts")
user = input("Username : ")

password = len(input("Password : "))
if password>8:
    print(f"Hi {user}, your password has been confirmed")
elif password<=8:
    attempts = 3
    while attempts > 0:
        print(f"You have {attempts} attempt(s)")
        remaining = 3
        password_c = len(input("Password : "))
        if password_c>8:
            print(f"hi {user}, your password has been confirmed")
            break
        else:
            attempts -=1
            if attempts == 0:
                print(f"Hi {user},You have failed to enter the correct password according to the criteria")