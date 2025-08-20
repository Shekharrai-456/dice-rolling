import random

while True:
    choice = input("Roll the dice?(y/n):").lower()
    if choice == 'y':
        dies_1 = random.randint(1,6)
        dies_2 = random.randint(1,6)
        print(f"{dies_1},{dies_2}")
    elif choice == 'n':
        print("Thank you for playing!!!")
        break
    else:
        print('Invalid Choice!!!')        
   