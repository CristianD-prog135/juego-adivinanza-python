import random

numero_secreto = random.randint(1, 101)
cantidad_intentos = 0
cantidadmaxima_intentos = 6
adivinado = False
print("¡Bienvenido al juego de adivinanzas!")

while not adivinado and cantidad_intentos < cantidadmaxima_intentos: 
    entrada1 = input("Introduce un número entre 1 y 100: ")
    numero = int(entrada1)

    if numero == numero_secreto:
        print("¡Felicidades! ¡Has adivinado el número!")
        adivinado = True
    elif numero < numero_secreto:
        print("Demasiado bajo. Intenta de nuevo.")
    else:
        print("Demasiado alto. Intenta de nuevo.")
    cantidad_intentos += 1
if not adivinado:
    print(f"Lo siento, has agotado tus intentos. El número secreto era {numero_secreto}.")    


#-----------------SE PUEDE REEMPLAZAR LA ULTIMA PARTE DEL CODIGO POR ESTA-------------------#
#if not cantidad_intentos < cantidadmaxima_intentos:
 #   print(f"Lo siento, has agotado tus intentos. El número secreto era {numero_secreto}.")