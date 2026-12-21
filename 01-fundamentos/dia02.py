#Nivel 1

#variables con tu nombre, apellido, edad, país y ciudad
nombre = "Ian"
apellido = "Morales" 
edad = 22
pais = "Argentina"
ciudad = "CABA"

print(nombre, apellido, edad, pais, ciudad)

#Creá las variables ticker = "YPFD", precio = 38500.0 y cantidad = 20
ticker = "YPFD"
precio = 38500.0
cantidad = 20

print(type(ticker))
print(type(precio))
print(type(cantidad))

# Largo del nombre 
print(len(nombre))

# Convertí "250" a entero, "3.75" a decimal y 1500 a texto
a = int("250")
b = float("3.75")
c = str(1500)

print(type(a),type(b),type(c))

#Nivel 2
#Mostrá el mínimo, el máximo, el promedio (redondeado a 2 decimales) y el rango (máximo menos mínimo).
precios = [1200, 1250, 1180, 1300, 1275]
print("Minimo:", min(precios))
print("Maximo:", max(precios))
print("Promedio:", round(sum(precios)/len(precios), 2))
print("Rango:", max(precios)-min(precios))

# Pedí al usuario su sueldo mensual y mostrá cuánto gana por año
sueldo = float(input("¿Cual es tu sueldo mensual? "))
print("Sueldo anual(con aguinaldo):", sueldo * 13)

#Intercambiá los valores de compra = 100 y venta = 120 usando asignación múltiple y mostralos.
compra = 100 
venta = 120
compra, venta = venta, compra
print(compra, venta) # 120 100

# Nivel 3
#Hacé un programa que pida: capital inicial, tasa mensual en porcentaje (por ejemplo 3 para 3%) y cantidad de meses. Que muestre el monto final con interés compuesto y la ganancia, los dos redondeados a 2 decimales.
capital_inicial = float(input("¿Cual es tu capital inicial? "))
tasa_mensual_porcentaje = float(input("¿Cual es la tasa mensual en porcentaje? ")) / 100
cantidad_de_meses = int(input("¿Por cuantos meses? "))

monto_final = capital_inicial * (1 + tasa_mensual_porcentaje) ** cantidad_de_meses
print("Monto final con interes compuesto:", round(monto_final, 2))

ganancia = monto_final - capital_inicial
print("Tus gannacias fueron de:", round(ganancia, 2))

#Hacé un programa que pida el precio de compra y el precio de venta de una acción, y muestre el rendimiento en porcentaje redondeado a 2 decimales.
''' primer intento
precio_compra = float(input("¿Cual es el precio de compra?"))
precio_venta =float(input("¿Cual es el precio de venta?"))
rendimientos = round(precio_venta-precio_compra, 2)
print("Los rendimientos a dia de hoy son de :", rendimientos)
'''
precio_compra = float(input("¿Cual es el precio de compra? "))
precio_venta =float(input("¿Cual es el precio de venta? "))
rendimientos = (((precio_venta/precio_compra)-1)*100)
print("Los rendimientos a dia de hoy son de:", round(rendimientos, 2), "%")

# Probá qué pasa si en el ejercicio 9 el usuario escribe cinco mil en vez de un número. Anotá en un comentario qué error aparece y qué significa.
'''
ValueError: could not convert string to float: 'cinco mil'
significa que no se pudo convertir la palbra "cinco mil" en un decimal
'''