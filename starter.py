def show_intro():
    print("==============================")
    print("     MYSTERY ESCAPE GAME")
    print("==============================")
    print()
    print("You wake up in a locked room.")
    print("You need to find a way to escape.")
    print()


def play_room():
    has_key = False
    score = 0

    while True:
        print()
        print("What do you want to do?")
        print("1. Check the door")
        print("2. Look under the table")
        print("3. Look at the window")
        print("4. Get a hint")

        choice = input("Choose 1, 2, 3 or 4: ")

        if choice == "1":
            if has_key:
                print()
                print("You use the key.")
                print("The door opens!")
                score += 5
                print("Score +5")
                print("Congratulations! You escaped the room!")
                print(f"Score = {score}")
                return
            else:
                print()
                print("The door is locked.")

        elif choice == "2":
            if has_key:
                print()
                print("There is nothing else under the table.")
            else:
                print()
                print("You found a small key!")
                has_key = True
                score += 1
                print("Score +1")

        elif choice == "3":
            print()
            print("The window is too high to reach.")

        elif choice == "4":
            print()
            print("Maybe there's something under the table.")
            score -= 1
            print("Score -1")

        else:
            print()
            print("Game over!")
            print(f"Score = {score}")
            return


def main():
    show_intro()
    play_room()


main()