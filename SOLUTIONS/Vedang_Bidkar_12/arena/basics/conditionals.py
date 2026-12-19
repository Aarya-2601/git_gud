# correct if else ladder to check if person is underage, normal citizen or senior citizen
# [0,18) -> underage, [18,60) normal age, [60,inf) senior citizen
# bonus, can you reduce ladder to a one liner?
age = int(input("Enter age:")) # ahh yes age is str , definitely

age_s = "invalid" if age<0 else "Underage" if age<18 else "Normal age" if age<60 else "senior citizen"
print(age_s)


# complete the match

day = int(input("Enter the day number:")) # dont forget to typecast to int

print("Today is:", end=" ") # how can you avoid printing newline here?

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
        print("Invalid")

# implement try catch

try:
    print(1/0)
except ZeroDivisionError: # ahh fix the syntax, also when u don't know the error what will u use?
    print("Cannot divide by zero")
finally:
    print("So u done?")






