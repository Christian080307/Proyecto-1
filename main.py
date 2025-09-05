from UI import imprimir
from UI import Final
from API import Filtrar
from API import Devolver_Departamento
import pandas as pd
from sodapy import Socrata

informacion = ()
informacion = imprimir ()

df = Filtrar (Devolver_Departamento (informacion[0]),informacion[1])

Final (df)





