numbers =[1.2,3,4,5,10]

squares =[]
for num in numbers:
    squares.append(num**2)

# list cpmprehnsion
squares = [num **2 for nim in numbers]
print(squares)

#create list and srore 5 none
list = [None for i in range(0,5)]
print(list)