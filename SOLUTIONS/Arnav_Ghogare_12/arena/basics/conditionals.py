# correct if else ladder to check if person is underage, normal citizen or senior citizen
# [0,18) -> underage, [18,60) normal age, [60,inf) senior citizen
# bonus, can you reduce ladder to a one liner?
from re import match


age = int(input("Enter age")) # ahh yes age is str , definitely
age = int(age) # typecast to int

if age >= 60:
    print("senior citizen")
elif age < 18:
    print("underage")
else:
    print("normal citizen")


# complete the match

day = int(input("Enter the day number")) # dont forget to typecast to int



match day:
    case 1:
        print("Monday")
    # fill in the rest
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday") 
    case 5:
        print("Friday")
    case 6:
        print("Saturday")   
    case 7:
        print("Sunday")
    case _:
        print("Invalid day number")


print("your day is", day) 

# implement try catch

try:
    print(1/0)
except ZeroDivisionError: # ahh fix the syntax, also when u don't know the error what will u use?
    print("what u tryna do bro, CANT DIVIDE BY ZERO")
finally:
    print("So u done?")






