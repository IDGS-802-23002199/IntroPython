'''
Pedir al usuario que ingrese 20 números repetidos y sin repetir los almacene
en una lista y luego muestre la lista ordenada de menor a mayor,
también nos diga cuantos son repetidos y cuántas veces se repitieron
separarlos entre pares e impares

'''
n=0
i=0
o=0
lista1 = []

while i < 20:
    i+=1
    o = input("Enter the number {}-20: ".format(i))
    lista1.append(int(o))

print(lista1)
lista1.sort()
print(lista1)

while n < 19:
    n+=1
    if lista1.count(lista1[n]) > 1:
        print("The number {} is repeated {} times".format(lista1[n], lista1.count(lista1[n])))

x = 0
for x in range (0,20,2):
    print("Numeros pares: ", lista1[x])

x = 1
for x in range (1,20,2):
    print("Numeros impares: ", lista1[x])








