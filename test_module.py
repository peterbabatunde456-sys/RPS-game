import r_p_s as game

while True:
    try:
        age = int(input("Enter your age: "))
    except TypeError:
        print("PLease enter a number")
        continue
    if age < 18:
        print("You are under aged, come back when you are 18")
        break
    else:
        print("You qualify.")
        game.play()
        break