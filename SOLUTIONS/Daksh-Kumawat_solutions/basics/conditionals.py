# correct if else ladder to check if person is underage, normal citizen or senior citizen
# [0,18) -> underage, [18,60) normal age, [60,inf) senior citizen
# bonus, can you reduce ladder to a one liner?
age = int(input("Enter age: ")) # ahh yes age is str , definitely

if age < 0:
    print("Why are you here?")
elif age < 18:
    print("Minor")
elif age < 60:
    print("Meh")
elif age <= 100:
    print("Bapuji")
else:
    print("Go away")

# Bonus one-liner:
print("Why are you here?" if age < 0 else "Minor" if age < 18 else "Meh" if age < 60 else "Bapuji" if age <= 100 else "Go away")


# complete the match

day = int(input("Enter the day number: ")) # dont forget to typecast to int

print("Today is: ", end="") # how can you avoid printing newline here?

match day:
    case 1:
        print("Monday")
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
        print("Funday !") 

# implement try catch

try:
    print(1/0)
except Exception: # ahh fix the syntax, also when u don't know the error what will u use?
    print("hmm why do you do this")
finally:
    print("Cooked?")