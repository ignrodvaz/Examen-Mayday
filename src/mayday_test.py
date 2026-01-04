from mayday import *

# 1. Carga de datos
datos = lee_desastres("./data/Mayday.csv")
print(f"Leídos {len(datos)} datos.")
print("Mostrando los 2 primeros:")
for dato in datos[:2]:
    print(dato)
        
print("Mostrando los 2 últimos:")
for dato in datos[-2:]:
    print(dato)

print("-----------------------------------------------------")

# 2. Prueba de ejercicios anteriores (ejemplo)
print("Ejercicio desastre con mas fallecidos en tierra:") 
print(desastres_con_fallecidos_en_tierra(datos, 5))

print("-----------------------------------------------------")

# 3. TEST EJERCICIO 3: Década con más colisiones
print("Test decada_mas_colisiones " + "="*45)

# Llamamos a tu función
decada, num_colisiones = decada_mas_colisiones(datos)

# Imprimimos el resultado con el formato exacto de la imagen
print(f"La década de {decada} fue la peor, con {num_colisiones} desastres con colisiones de aeronaves.")


print("-----------------------------------------------------")
print("EJERCICIO 4 MAYOR PERIODO SIN DESASTRES")
dias, fecha_inicio, fecha_fin = mayor_periodo_sin_desastres(datos)
print(f"El mayor periodo sin desastres comienza el {fecha_inicio}, termina el {fecha_fin} y dura {dias} días.")
dias, fecha_inicio, fecha_fin = mayor_periodo_sin_desastres(datos, "Taking-off")
print(f"El mayor periodo sin desastres durante la operación Taking-off comienza el {fecha_inicio}, termina el {fecha_fin} y dura {dias} días.")
dias, fecha_inicio, fecha_fin = mayor_periodo_sin_desastres(datos, "Landing")
print(f"El mayor periodo sin desastres durante la operación Landing comienza el {fecha_inicio}, termina el {fecha_fin} y dura {dias} días.")

print("-----------------------------------------------------")
print("EJERCICIO 5 ESTADISTICAS POR OPERACION")
def test_ejercicio_5(datos):
    print(f"Test estadisticas_por_operacion {'='*50}")
    
    # Test 1: Sin límite
    print("Las estadísticas por operación son:")
    res1 = estadisticas_por_operacion(datos)
    for operacion, valores in res1.items():
        print(f"     ('{operacion}', {valores})")
        
    # Test 2: Con límite 0.15
    limite = 0.15
    print(f"Las estadísticas por operación con tasa de supervivencia menor a {limite} son:")
    res2 = estadisticas_por_operacion(datos, limite)
    for operacion, valores in res2.items():
        print(f"     ('{operacion}', {valores})")

test_ejercicio_5(datos)
# Ejemplo de cómo llamarlo (asumiendo que tu lista se llama 'lista_desastres')
# test_ejercicio_5(lista_desastres)
print("-----------------------------------------------------")
print("EJERCICIO EXTRA")
modelo = modelo_mas_siniestros(datos)
print(f"El modelo implicado en mayor número de desastres aéreos es {modelo}")