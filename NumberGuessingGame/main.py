import random

guessedNumber = random.randint(1, 100)

guess = int(input("Chal number guess kar 😁 :"))
counter = 1

while guessedNumber != guess:
    if guessedNumber > guess:
        print("Number thoda jyda hai! 📈")
    else:
        print("Number thoda kam hai! 📉")

    guess = int(input("Enter your guessed number: "))
    counter += 1
    
print(f"Congratulation! 🎉🎉🎉 You guessed the correct number in {counter} guesses.")
 