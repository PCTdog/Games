# Rock, Paper, Scissors
import numpy as np
import random
import tkinter as tk



def rock():
    """
    
    """
    while True:    
        possibilities = ["rock", "paper", "scissors"]
        Benutzereingabe = input("Choose Rock, Paper or Scissors:")
        benutzereingabe = Benutzereingabe.lower()
        choice = random.choice(possibilities)
        print("Your Choice:"+benutzereingabe)
        print("computers Choice:"+ choice)

        if choice == benutzereingabe:
            print("Draw!")
        elif choice == "rock" and benutzereingabe == "scissors":
            print("Computer won!")
        elif choice == "paper" and benutzereingabe == "rock":
            print("Computer won!")
        elif choice == "scissors" and benutzereingabe == "paper":
            print("Computer won!")
        elif choice == "rock" and benutzereingabe == "paper":
            print("You won!")
        elif choice == "paper" and benutzereingabe == "scissors":
            print("You won!")
        elif choice == "scissors" and benutzereingabe == "rock":
            print("You won!")
        else:
            print("Please consider to choose one of the options and try again")

        if input("Want to play again? ") != "yes":
            break


def numbers_guessing_game():
    
    """
    Number Guessing Game
    """
    while True:
        value = random.randint(0, 100)
        Tries = int(input("Count of Tries:"))
        number_of_tries = 0
        number = int(input("which number do you want to try first:"))

        while number != value:
            if number_of_tries > Tries:
                print("Sorry, You couldn't make it in your Tries")
                print("The correct number was:" + str(value))
                break
            elif number < value:
                print("Your guess is to small")
                number_of_tries = number_of_tries +1
                number = int(input("Which number do you choose next:"))
            elif number > value:
                print("Your guess is to big")
                number_of_tries = number_of_tries +1
                number = int(input("Which number do you choose next:"))
            else:
                break
        print("That's right! The Number is "+ str(value))
        print("Count of Tries you needed:"+str(number_of_tries))
        if input("Want to play again? ") != "yes":
            break
        
def hang_man():

    """
    Hang man Game
    """
    while True:

        with open("/home/pc-taulant/Python_Projekts/words.txt", "r", encoding="utf-8") as file:
            wordlist = file.read().splitlines()


        #wordlist = load_wordlist("/home/pc-taulant/Python_Projekts/words.txt")
        random_word = random.choice(wordlist)


        random_word_change = random_word.lower()
        guess = "_" * len(random_word)
        lives = int(input("How many lives do you want to have? "))
        alphabet = "abcdefghijklmnopqrstuvwxyz-"
        print(guess)

        while random_word != guess:
            if lives == 0:
                print("You fainted")
                print("The Solution was: " + random_word)
            
                break
            else:
                guessed_char = input("Which Character do you want to try? ")
                alphabet = alphabet.replace(guessed_char,'')
                if random_word_change.find(guessed_char) == -1:
                    lives = lives - 1

                for i in range(len(random_word)):
                    if random_word_change.find(guessed_char) == -1:
                        break
                    
                    char_index = random_word_change.find(guessed_char)
                    guess_list = list(guess)
                    guess_list[char_index] = guessed_char
                    guess = ''.join(guess_list)
                    random_word_change = random_word_change.replace(guessed_char, "_", 1)
                print("Your remaining lives: " +str(lives))
                print('Characters to choose from '+alphabet)
                print(guess)
        if random_word == guess:
            print("Congratulations!! you guessed the word: " + guess)
            break
        if input("Want to play again? ") != "yes":
            break










Games= ["Rock, Paper, Scissors", "Number Guessing", "Hang man game"]

print("Games you can play:"+str(Games))
Game = input("Which game would you like to play?")
if Game.lower() == "rock, paper, scissors":
    rock()
elif Game.lower() =="number guessing":
    numbers_guessing_game()
elif Game.lower() =="hang man game":
    hang_man()
else:
    print("No game chosen or wrong name")



"""


def get_entry_value():
    value = entry.get()
    print("Eingabetext:", value)




print("Games:-Rock, Paper, Scissors")



window = tk.Tk()
greeting = tk.Label(text= "Python rocks!",
                    fg="white",
                    bg="black")
button = tk.Button(
    text= "Click me!",
    command= get_entry_value,
    width= 25,
    height=5,
    fg="yellow",
    bg="red"
)
entry = tk.Entry(fg="red", bg="black", width=50)
textbox=tk.Text()

textbox.pack()
greeting.pack()
entry.pack()
button.pack()


window.mainloop()

"""