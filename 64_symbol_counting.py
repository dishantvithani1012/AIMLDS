# write a program to count symbols 
name = input("Enter your name and deetails : ")

symbols =['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '_', '=', '+', '[', ']', '{', '}', '\\', '|', ';', ':', "'", '"', ',', '.', '<', '>', '/', '?', '`', '~']

count = 0
for letter in name:
    for letter in symbols:
        count = count +1
print(f"No of symbols ={count}")