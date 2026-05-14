# JUNIOR JAVIER ALOMIA
# GRUPO: 481
#programa: INGENIERIA EN TELECOMUNICACIONES
#CODIGO FUENTE: AUTORIA PROPIA


#MATRIZ DEL MENU
MENU= [
    ["hamburguesa","comida rapida", 18000]
    ["pizza", "comida rapida", 25000]
    ["ensaldad","saludable", 15000]
    ["jugo natural", "bebida", 8000]
    ["pasta", "italiana", 15000]
    ["lasaña", "italiana", 15000]
]
 
 #categoria y prtecio
categoria_objetivo = "italiana"
precio = 15000


#funcion precio final
def calcular_precio_final(categoria, preico_base):
    if categoria == categoria_objetivo and preico_base > precio:
        descuento = preico_base * 0.15
        precio_final = preico_base - descuento
    else:
        precio_final = preico_base

        return precio_final 

#resultados
print ("Menu del restaurante\n")

for producto in MENU:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

precio_final = calcular_precio_final(categoria, precio_base)

print(f"producto: {nombre}")
print(f"categoria:{categoria}")
print(f"Precio Base: ${precio_base:,.0f}")
print(f"Precio Final: ${precio_final:,.0f}")
print("-" * 40)