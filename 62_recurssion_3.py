#write a program to convert decimal number into hexadecimal number system 

def hexadecimal(number):
    if number>0:
        remainder = number %16
        number = number//16

        if remainder ==10:
            remainder ='A'
        elif remainder =='11':
            remainder='B'
        elif remainder =='12':
            remainder = 'C'
        elif remainder =='13':
            remainder = 'D'
        elif remainder =='14':
            remainder ='E'
        elif remainder =='15':
            remainder ='F'
        
        hexadecimal(number)
        print(remainder,end='')

number = int(input("Enter Number "))
hexadecimal(number)
