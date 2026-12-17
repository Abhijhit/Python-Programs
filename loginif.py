#login validation with nested checks
username=input("enter username")
password =input("enter password")
is_active = True

if username:
    if password:
        if is_active:
            print("login succesful")
        else:
            print("account is not active")
    else:
        print("password required")
else:
    print("username required")