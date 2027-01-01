#DONE

# print all multiples of 5 in [1,100]
for i in range (5,100,5):
    print(i,end=" ")
print("\n") # print new line after printing all multiples of 5

for i in range(3,99,4): # start, stop, step , range is [start,stop)
    print(i,end=" ")
print("\n") # print new line after printing all multiples of 4 starting from 3

names = ["Avanish","Awwab","Nathan"]
nicknames = ["Amar","Akbar","Anthony"]

for name,nickname in zip(names, nicknames): # wow cool new function
    print(f"Name:  {name:15} , Nickname: {nickname}") #  fill this at least

print("\n") # print new line after printing all names and nicknames

# try zip for adding this array to the above 2 and printing all 3 in loop
hobbies = ["Marvel","Anime","Games"]

mess = zip(names,nicknames,hobbies)
print(list(mess))

choice = 'y'

while choice == 'y': # case insensitive with the .lower thing
    choice = input("Enter choice [y/n] : ").lower()
