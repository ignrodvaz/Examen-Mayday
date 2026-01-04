from typing import NamedTuple
from datetime import datetime, date, time
from collections import defaultdict
import csv

Vuelo = NamedTuple("Vuelo",     
  [("operador", str), # Compañía aérea que operaba el vuelo (opcional)
   ("codigo", str),   # Código de vuelo (opcional)
   ("ruta", str),     # Ruta del vuelo (opcional)
   ("modelo", str)])  # Modelo de avión que operaba el vuelo (opcional)

Desastre   = NamedTuple("Desastre",     
  [("fecha", date),                 # Fecha del desastre aéreo
    ("hora", time | None),        # Hora del desastre (opcional)  
    ("localizacion", str),        # Localización del desastre
    ("supervivientes",int),       # Supervivientes
    ("fallecidos",int),           # Fallecidos    
    ("fallecidos_en_tierra",int), # Fallecidos en tierra (no eran pasajeros del vuelo)
    ("operacion",str),        # Momento operativo del vuelo cuando ocurrió el desastre   
    ("vuelos", list[Vuelo])]) # Vuelos implicados en el desastre

def lee_desastres(ruta:str)->list[Desastre]:
    with open(ruta, 'rt', encoding="utf-8") as f:
        lector = csv.reader(f, delimiter=";")
        next(lector)
        lista_accidentes = []
        for (fecha, hora, localizacion, operador, codigo, ruta, modelo, supervivientes, fallecidos, fallecidos_en_tierra, operacion) in lector:
            fecha = parsea_fecha(fecha)
            hora = parsea_hora(hora)
            supervivientes = int(supervivientes)
            fallecidos = int(fallecidos)
            fallecidos_en_tierra = int(fallecidos_en_tierra)
            vuelos = parsea_vuelos(operador, codigo, ruta, modelo)
            desastres = Desastre(fecha, hora, localizacion, supervivientes, fallecidos, fallecidos_en_tierra, operacion, vuelos)
            lista_accidentes.append(desastres)
    return lista_accidentes
  
def parsea_fecha(fecha:str) -> date:
  fecha = datetime.strptime(fecha, "%d/%m/%Y").date()
  return fecha

def parsea_hora(hora:str) -> time:
  if not hora:
    return None
  hora = datetime.strptime(hora, "%H:%M").time()
  return hora

def parsea_vuelos(operadores:str, codigos:str, rutas:str, modelos:str) -> list[Vuelo]:
  lista_operadores = operadores.split("/")
  lista_codigos = codigos.split("/")
  lista_rutas = rutas.split("/")
  lista_modelos = modelos.split("/")
  
  lista_final = []
  for i in range(len(lista_operadores)):
    operador = lista_operadores[i].strip()
    codigo = lista_codigos[i].strip()
    ruta = lista_rutas[i].strip()
    modelo = lista_modelos[i].strip()
    
    mi_vuelo = Vuelo(operador, codigo, ruta, modelo)
    lista_final.append(mi_vuelo)
    
  return lista_final

def desastres_con_fallecidos_en_tierra(desastres:list[Desastre],n:int|None=None)->list[tuple[str,date,time,int]]:
  nueva_lista = sorted(desastres, key=lambda x: x.fallecidos_en_tierra, reverse=True)
  seleccion = nueva_lista[:n]
  resultado = [(d.localizacion, d.fecha, d.hora, d.fallecidos_en_tierra) for d in seleccion]
  return resultado

def decada_mas_colisiones(desastres:list[Desastre]) -> tuple[int,int]:
  accidentes_por_decada = {} 
  for desastre in desastres:
    if len(desastre.vuelos) >= 2:
      decada = (desastre.fecha.year // 10) * 10
      if decada in  accidentes_por_decada:
        accidentes_por_decada[decada] += 1
      else:
        accidentes_por_decada[decada] = 1
  res = max(accidentes_por_decada.items(), key=lambda x:x[1])
  return res

def mayor_periodo_sin_desastres(desastres:list[Desastre], operacion:str|None=None)-> tuple[date, date, int]:
  filtrado = []
  for desastre in desastres:
    if operacion is None or desastre.operacion == operacion:
      filtrado.append(desastre)

  filtrado.sort(key=lambda desastre:desastre.fecha)
  
  duracion_max = -1
  fecha_ini, fecha_fin = None, None
  for i in range (len(filtrado) - 1):
    d1 = filtrado[i].fecha
    d2 = filtrado[i+1].fecha
    
    diferencia = (d2 - d1).days
    
    if diferencia > duracion_max:
      duracion_max = diferencia
      fecha_ini = d1
      fecha_fin = d2
  return (duracion_max, fecha_ini, fecha_fin)


def estadisticas_por_operacion(desastres: list[Desastre], limite_tasa_supervivencia:float|None=None) ->dict[str,tuple[int,float,float]]:
  acumulador = defaultdict(lambda: [0, 0.0, 0.0])
  for desastre in desastres:
    tasa_supervivencia = desastre.supervivientes / (desastre.supervivientes + desastre.fallecidos)
    if limite_tasa_supervivencia is None or tasa_supervivencia <= limite_tasa_supervivencia:
      datos = acumulador[desastre.operacion]
      datos[0]+=1 #sumamos uno al contador de esa operacion por ejemplo Landing
      datos[1]+=desastre.supervivientes #Acumulamos los supervivientes de la operacion
      datos[2]+=desastre.fallecidos #Acumulamos los fallecidos de la operacion
      
  resultado_final = {}
  for operacion, datos in acumulador.items():
    conteo = datos[0]
    media_supervivientes = datos[1] / conteo
    media_fallecidos = datos[2] / conteo
    
    resultado_final[operacion] = (conteo, media_supervivientes, media_fallecidos)
    
  return resultado_final

def modelo_mas_siniestros(desastres: list[Desastre]) ->str:
  acumulador = defaultdict(int)
  for desastre in desastres:
    modelos_unicos = set()
    for vuelo in desastre.vuelos:
      if vuelo.modelo and vuelo.modelo.strip():
        modelos_unicos.add(vuelo.modelo.strip())
      
    for modelo in modelos_unicos:
      acumulador[vuelo.modelo] += 1
      
  return max(acumulador, key=acumulador.get)