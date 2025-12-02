
def suma_digitos(digitos):
    suma = 0
    for i in digitos:
        suma += int(i)
    return suma

digitos = input("Ingrese los dígitos que desea sumar: ")

resultado = suma_digitos(digitos)
print("La suma de los dígitos es:", resultado)