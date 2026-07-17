import random

def guess (x):

    random_number = random.randint(1,x)

    guess = 0

    while guess != random_number:
        guess = int(input(f"Advinhe o numero entre 1 e {x}: "))

        if guess < random_number:
            print("Advinhe mais uma vez... muito baixo") 

        elif guess > random_number:
            print("Advinhe de novo... muito alto")

    print(f"Eba!!! Voce conseguiu acertar: {random_number} !!")

guess(10)



