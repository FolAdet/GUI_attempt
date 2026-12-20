def user_choice():
    valid_choice = ["A", "B", "C", "D"]

    choice = input("Selct your action (A, B, C, D): ").strip().upper()
    while choice not in valid_choice:
        print("INVALID INPUT. TRY AGAIN")
        choice = input("Selct your action (A, B, C, D): ").strip().upper()

    return choice

