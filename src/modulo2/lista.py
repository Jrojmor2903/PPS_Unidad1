import funciones
lista =  [6,14,11,3,2,1,15,19]
minLista = min(lista)
maxLista = max(lista)
valor = input("Indique un número para verificar si esta en la lista: ")

if funciones.estaEnRango(valor,minLista,maxLista):
    if funciones.estaEnLista(valor, lista):
        print(f"Tu número {valor} esta en la lista")
    else:
        print("Tu número no esta en la lista")
else:
    print("El número es menor de 1 y mayor de 20 o no es un número")