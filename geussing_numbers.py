import random
g_number =  random.randint(1, 101)
try:
    while True:
        x = int(input("guess the number from 1 to 100 "))
        if x == g_number:
            print('Congrats you find the guessed number')
            break
        elif x < g_number:
            print("Too low")
        elif x > g_number:
            print('Too high')
        else:
            print("invalid input")
except ValueError:
    print('pls enter a valid number!')
