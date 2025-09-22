import random

min_value = int(input("Enter the minimum value: "))
max_value = int(input("Enter the maximum value: "))


number = random.randint(min_value,max_value)
attempts = 10


if min_value < 0 or max_value < 0:
    print("Enter a positive number")
    exit()
elif min_value > max_value:
    print("minimum value must be lower than maximum number")
    exit()
elif min_value == max_value:
    print("mininum number and maximum number cannot be equal")
    exit()
    
while True:
    try:
        guessed_number = int(input(f"Guess the number between {min_value} and {max_value}: "))
        attempts -= 1
        if attempts <= 0:
            print(f"The number is {number}.Game over! Better luck next time.")
            break
        if number < guessed_number:
            print("Too high! Try again")
        elif number > guessed_number:
            print("Too low! Try again")
        else:
            print(f"Congratulations! You guessed the number in {attempts} attempts")
            break
    except ValueError:
        print("Please enter a valid number")
    
   
        