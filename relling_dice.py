import random
# Ask: Roll the dice

while True:
    users = input('Roll the dice (y/n)').lower()
    if users == 'y':
        #generate two random numbers
        x = random.randint(1, 100)
        y = random.randint(1, 100)
    #   print them
        print(f"({x}, {y})")
    # if user enters n
    elif users == 'n':
    #    print thanks for playing
    #    Terminate
        print('Thanks for playing')
        break

    else:
        print("Invalid choice")
    #    Invalid choice

