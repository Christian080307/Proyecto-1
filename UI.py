from API import Filtrar
import pandas as pd
from sodapy import Socrata

def imprimir ():
    print ("Datos de COVID-19 en Colombia")
    departamento = input("Ingrese el nombre del departamento a consultar: ").strip()
    limite = int(input("Ingrese el número de registros a obtener: "))
    return [departamento,limite]


    
    
def Final (df): 
    print(df.to_string(index=False))