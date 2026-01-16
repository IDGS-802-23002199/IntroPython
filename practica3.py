'''
imprimir la tabla de multiplicar del x utilizando un ciclo for

dame x 

'''
x = int(input("Enter a number to multiply: "))

for i in range(1,11):
    print("{} x {} = {}".format(x,i,x*i))