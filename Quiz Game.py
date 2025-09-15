print("Welcome to my game!")

correct_counter = 0
incorrect_counter = 0

start = input("Would you like to play? ")

# Questions are just for testing!

if start != "yes":
    quit()

player_name = input("What is your name? ")

first_question = "What is the color of the sky?"

print(first_question)

first_answer = input()

if first_answer == "blue":
    print("Correct!")
    correct_counter += 1
else:
    print("Wrong answer!")
    incorrect_counter += 1

second_question = "Is the sky blue?"

print(second_question)

second_answer = input()

if second_answer == "yes":
    print("Correct!")
    correct_counter += 1
else:
    print("Wrong answer!")
    incorrect_counter += 1

if correct_counter >= incorrect_counter:
    print(f"Congratulations! You won with {correct_counter} correct answers and {incorrect_counter} incorrect answers!")
elif correct_counter < incorrect_counter:
    print(f"Sorry you failed the test with {incorrect_counter} incorrect "
          f"answers and {correct_counter} correct answers!")
