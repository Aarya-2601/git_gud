# this is the shorter version using the eval function

choice = 'y'
while choice.lower() == 'y':
    try:
        eqn = input("Enter a math eqn; brackets allowed")
        result = eval(eqn)
        print("Output: ", result)
    except:
        print("Error")
    finally:
        choice = input("Enter Y or y to continue")