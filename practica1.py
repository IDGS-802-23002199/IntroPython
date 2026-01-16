'''operación de multiplicación de a x b utilizando sumas
    a=3
    b=4
    salida: 3+3+3+3=12
'''

a = 0
b = 4
x = 0
tem = ""
sum = 0

while x < b:
    x+=1
    a = int(input("Enter a number: "))
    print("You entered: ", a)
    tem+=str(a)+ ("+")
    sum+=a

print(tem, "=", sum)
