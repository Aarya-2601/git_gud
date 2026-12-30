# correct if else ladder to check if person is underage, normal citizen or senior citizen
# [0,18) -> underage, [18,60) normal age, [60,inf) senior citizen
# bonus, can you reduce ladder to a one liner?
age = int(input("Enter age: ")) # ahh yes age is str , definitely

if age <= 18:
    print("Lil bro")
elif age < 60:
    print("Pay up taxes, person")
else:
    print("U still good, unc?")


# complete the match

day = int(input("Enter the day number: ")) # dont forget to typecast to int

print("Today is: ", end = " ") # how can you avoid printing newline here?

match day:
    case 1:
        print("Monday")
    case 2:
        print("tuesday")
    case 3:
        print("wednesday")
    case 4:
        print("thursday")
    case 5:
        print("friday")
    case 6:
        print("saturday")
    # fill in the rest
    case _:
        print("Funday !") 

# implement try catch

try:
    print(1/0)
except ZeroDivisionError: # ahh fix the syntax, also when u don't know the error what will u use?
    print("what u tryna do bro")
finally:
    print("So u done?")