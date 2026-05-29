while True: 

   n1 = (input("Ingresa un número entero (distinto de 0 para iniciar, 0 para Finalizar el programa): "))
   
   if n1.isdigit():
    if n1 == "0" :
     print("eñ programa finalizado")
     print("-------------------------")
    else:
     print("El programa inicio ")
    break
   else:
      print("el Programa a finalizado" )
      print("-------------------------")
   
    
            
frase = input("Ingresa una palabra o frase para contar sus caracteres: ")
cantidad_caracteres = len(frase)
print(f"La Cantidad de caracteres es: {cantidad_caracteres}")

factorial = 1
for i in range(1, cantidad_caracteres + 1):
    factorial *= i
print(f"Factorial de {cantidad_caracteres}! es: {factorial}")

if factorial % 2 == 0:
    print(f"El factorial {factorial} es: PAR")
else:
    print(f"El factorial {factorial} es: IMPAR")
        
print("----------------------------------------")

while True: 

   n1 = (input("Ingresa un número entero (distinto de 0 para iniciar, 0 para Finalizar el programa): "))
   
   if n1.isdigit():
    if n1 == "0" :
     print("el programa finalizado")
     print("-------------------------")
    else:
     print("El programa inicio ")
    break
   else:
      print("el Programa a finalizado" )
      print("-------------------------")
