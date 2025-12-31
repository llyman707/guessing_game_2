import random

easy_level_turns = 10
hard_level_turns = 5

def check_answer(user_guess, actual_answer, turns):
    if user_guess > actual_answer:
        print("Too High")
        return turns -1
    elif user_guess < actual_answer:
        print("Too Low")
        return turns -1
    else:
        print(f"You got it! The answer was {actual_answer}")

def set_difficulty():
    difficulty = input("Choose a difficulty. Type 'easy' or 'hard': ")
    if difficulty == 'easy':
        return easy_level_turns 
    else: 
        return hard_level_turns

def game():
    print("Welcome to the Number Guessing Game!")
    print("I am thinking of a number between 1 and 100.")

    answer = random.randint(1, 100)
    
    turns = set_difficulty()

    guess = 0
    while guess != answer:
        print(f"You have {turns} guesses left")
        guess = int(input("Make a guess: "))
        turns = check_answer(guess, answer, turns)
        if turns == 0:
            print("You run out of guesses, you lose")
            return 
        elif guess != answer:
            print("Guess again.")
game()

