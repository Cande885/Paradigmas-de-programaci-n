nota1=float(input("ingresa la nota:  "))
nota2=float(input("ingresa la nota:  "))
nota3=float(input("ingresa la nota:  "))

#calcular el promedio
promedio= int(nota1+nota2+nota3)/3

#mostrar el resultado
print(f"promocionado es:{promedio:.2f}")

#clasificar segun el promedio
if promedio >= 7:
  print("promocionado")
elif promedio >=4:
    print("regular")
else:
    print("desaprobado")
