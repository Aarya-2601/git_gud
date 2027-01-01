#DONE

# correct if else ladder to check if person is underage, normal citizen or senior citizen
# [0,18) -> underage, [18,60) normal age, [60,inf) senior citizen
# bonus, can you reduce ladder to a one liner? ( what ?)
age = int((input("Enter age"))) # typecast to int

if age < 18:
    print("U underage")
elif age < 60:
    print("U normal citizen")
else:
    print("U senior citizen")


# complete the match

day = int(input("Enter the day number")) # typecast to int

print("Today is: ") # how can you avoid printing newline here?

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
except ZeroDivisionError: # ahh fix the syntax, also when u don't know the error what will u use?
    print("ye cant divide by zero")
except Exception as e:
    print("hoe did we get here ?: ", e)
finally:
    print("i am done gng ")






