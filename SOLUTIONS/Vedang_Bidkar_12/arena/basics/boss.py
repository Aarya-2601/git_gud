choice = 'y'

while choice =='y' or choice == 'Y': # make 'Y' valid too
    try:
        # typecast the below 2 to a list
        
        numbers =[int(x) for x in input("Enter the input numbers separated by spaces: ").split()]
        operators = input("Enter operators between them: ").split()

        # check length matching
        
        if (len(numbers) - len(operators)) != 1: # this seems odd... u might say it's ... off by one
            print("Invalid number of numbers or operators") # replace wiht better message :)
        exit
        a=numbers[0]
        flag = False # huh this seems inverted
        for i in range(len(operators)): # indexing range fix
            b, op = numbers[i+1], operators[i]
            # correct the ops
            match op:
                case '+':
                    a += b
                case '-':
                    a -= b
                case '*':
                    a *= b
                case '/':
                    a /= b
                case '%':
                    a %= b
                case '//':
                    a //= b
                case '**':
                    a **= b
                case _:
                    flag = True
                    break
        if flag:
            print("Invalid ops vro")
            exit

        print(f"Output: {a}")
    except Exception:
        print(f"Exception: ...") # print exception
    finally:
        choice = input("Do you want to continue? [y/n] : ") # always ask before ending

# can you make the code shorter and with improved answer? 
# like handling any basic arithmetic equation (that may have brackets too) ?
# u might wanna find a special function in python