password = input("create your password")
user_name = input("whats ur name?")

while True:
    user_login = input("please type your password")
    if user_login != password:
        print("access denied, pls retry")
    elif user_login == password:
        print(f"welcome {user_name}")
        break

