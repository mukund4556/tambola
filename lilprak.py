import random

def tambola_game():
    print("🎉 Welcome to Tambola Game 🎉")

    numbers = list(range(1, 91))   
    random.shuffle(numbers)        

    drawn_numbers = []

    while numbers:
        choice = input("\nDraw next number? (yes/no): ").lower()

        if choice != "yes":
            print("Game stopped.")
            break

        number = numbers.pop()     
        drawn_numbers.append(number)

        print("🎯 Number Drawn:", number)
        print("Numbers so far:", drawn_numbers)

    print("\n===== Game Over =====")
    print("Total numbers drawn:", len(drawn_numbers))

tambola_game()
