#username_policy.ip
MIN_LENGTH =3
MAX_LENGTH =12
def clean(username):
    return username.strip and username.lower() 

def bad_character(username):
    for ch in username :
        if not(ch.isalpha() or ch.isdecimal() or ch=="_"):
            return ch

    return ""

def policy_problem(username):
    if len(username)<MIN_LENGTH or len(username)>MAX_LENGTH:
     return f"[{username}]: length must be 3 to 12 "
    
    if not username[0].isalpha():
        return "it must start with a letter"

    bad = bad_character(username)
    if bad != "":
        return f"the character {bad} is not allowed."

    return ""
def main():
    username = clean(input("new username: "))
    problem = policy_problem(username)

    if problem == "":
        print(f"Accepted [{username}].")
    else:
        print(f"Rejected [{username}]: {problem}")


main()