def si_es_palindromo(cadena):
    return cadena == cadena[::-1]

cadena = input("Ingrese una cadena de texto: ")

if si_es_palindromo(cadena):
    print("La cadena es un palíndromo.")
else:
    print("La cadena no es un palíndromo.")
