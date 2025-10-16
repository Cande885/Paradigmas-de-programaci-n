num=int(input("ingrese un numero entero positivo: "))

if num < 0:
     print("error el numero debe ser positivo")
elif num < 10:
    print("el numero tiene 1 cifra.")
elif num < 100:
    print("el numero tiene 2 cifras.")
elif num < 1000:
      print("el numero tiene 3 cifras.")
else:
    print("error el numero tiene mas de 3 cifras.")