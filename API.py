import pandas as pd
from sodapy import Socrata

def Devolver_Departamento(nombre_departamento):
    departamentos_divipola = {
        "amazonas": "91",
        "antioquia": "05",
        "arauca": "81",
        "atlantico": "08",
        "atlántico": "08",
        "bolívar": "13",
        "bolivar": "13",
        "boyacá": "15",
        "caldas": "17",   
        "caquetá": "18",
        "casanare": "85",
        "cauca": "19",
        "cesar": "20",
        "chocó": "27",
        "choco": "27",
        "córdoba": "23",
        "cordoba": "23",
        "cundinamarca": "25",
        "guainía": "94",
        "guainia": "94",
        "guaviare": "95",
        "huila": "41",
        "la guajira": "44",
        "magdalena": "47",
        "meta": "50",
        "nariño": "52",
        "norte de santander": "54",
        "putumayo": "86",
        "quindío": "63",
        "quindio": "63",
        "risaralda": "66",
        "san andrés": "88",
        "san andres": "88",
        "santander": "68",
        "sucre": "70",
        "tolima": "73",
        "valle del cauca": "76",
        "vaupés": "97",
        "vaupes": "97",
        "vichada": "99",
        "bogotá d.c.": "11",
        "bogota": "11"   
    }
    clave = nombre_departamento.lower().strip()
    return departamentos_divipola.get(clave)

def Filtrar(nombre_departamento, limite_registros):
    client = Socrata("www.datos.gov.co", None)
    results = client.get(
        "gt2j-8ykr",
        limit=limite_registros,
        where=f"departamento='{nombre_departamento}'"
    )
    df = pd.DataFrame.from_records(results)
    
    columnas_deseadas = {
        "ciudad_municipio_nom": "Ciudad",
        "departamento_nom": "Departamento",
        "edad": "Edad",
        "fuente_tipo_contagio": "Tipo",
        "estado": "Estado",
        "pais_viajo_1_nom": "País de procedencia"
    }
    columnas_presentes = ["ciudad_municipio_nom","departamento_nom","edad","fuente_tipo_contagio","estado"]
    df_filtrado = df[columnas_presentes].rename(columns=columnas_deseadas)

    
    return df_filtrado
