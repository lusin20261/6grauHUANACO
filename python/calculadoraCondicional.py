print("====================")
print("   MI CALCULADORA   ")
print("====================")

while True:
     print("")
     print("¿que operacion deseas realizar?")
     print("1. Sumar")
     print("2. Restar")
     print("3. Multiplicacion")
     print("4. division")
     print("5. potencia")
     print("6. radicacion")
     print("7. Salir") 
     print("--------------------------")

     opcion = input("Elige una opcion: ")

     if opcion == "1":    
        num1 = input ("ingresa el primer numero: ")
        num1 = int(num1)
        num2 = input ("ingresa el segundo numero: ")
        num2 = int(num2)
        print("el resultado de la suma es:",num1+num2)

     elif opcion == "2":
         num1 = input ("ingresa el primer numero: ")
         num1 = int(num1)
         num2 = input ("ingresa el segundo numero: ")
         num2 = int(num2)
         print("el resultado de la resta es:",num1-num2)

     elif opcion == "3":
         num1 = input ("ingresa el primer numero: ")    
         num1 = int (num1)
         num2 = input ("ingresa el segundo numero: ")
         num2 = int (num2)
         print("el resultado de la multiplicacion:",num1*num2)

     elif opcion == "4":
         num1 = input ("ingresa el primer numero: ")
         num1 = int (num1)    
         num2 = input ("ingresa el segundo numero: ")
         num2 = int (num2)
         print("el resultado de la division:",num1/num2)

     elif opcion == "5": 
         num1 = input ("ingresa el primer numero: ")
         num1 = int (num1)
         num2 = input ("ingresa el segundo numero: ")
         num2 = int (num2)
         print("el resultado de la potencia:",num1**num2)

     elif opcion == "6":
         num1 = input ("ingresa el primer numero: ")  
         num1 = int (num1)
         num2 = input ("ingresa el segundo numero: ")       
         num2 = int (num2)
         print("el resultado de la radicacion:",num1**(1/num2))
     elif opcion == "7":
         print("¡gracias por usar la calculadora!")
         break

     else:
         print("opcion incorrecta.intenta nuevamente") 

         print("=======================") 
         print   ("¡hasta pronto!")   
         print("=======================")       