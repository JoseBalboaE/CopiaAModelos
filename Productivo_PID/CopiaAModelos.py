# -*- coding: utf-8 -*-
"""
Created on Fri Nov 12 10:47:12 2021

@author: tomas
"""

# -*- coding: cp1252 -*-
#Rutina para crear carpetas y Copiar archivos Base
#Creado por José Rosales Garrido
import datetime
from datetime import date,timedelta
import calendar
import os
import shutil
import urllib
from urllib.request import urlretrieve
import zipfile

def arreglo(num):
    if num<10:
        num = "0"+str(num)
    else:
        num = str(num)
    return num


input_day = input("Ingresar el día de la PID ( Día en curso = 0 , Día siguiente = 1, Fecha manual (YYYYMMDD) = 9)")

try:
    input_day = int(input_day)
    if input_day == 0:

        fechaAct = date.today()
        dia      = fechaAct.day
        mes      = fechaAct.month
        ano      = fechaAct.year

        dia      = arreglo(dia)
        mes      = arreglo(mes)
        ano      = str(ano)

    elif input_day ==1 :

        fechaAct = date.today() + timedelta(1)
        dia      = fechaAct.day
        mes      = fechaAct.month
        ano      = fechaAct.year

        dia      = arreglo(dia)
        mes      = arreglo(mes)
        ano      = str(ano)
    
    elif input_day == 9:

        input_day = input("Ingresar el día de la PID (ejemplo: 20240925)")

        try:

            fechaAct = date(int(input_day[0:4]), int(input_day[4:6]), int(input_day[6:8]))
            dia      = fechaAct.day
            mes      = fechaAct.month
            ano      = fechaAct.year
            ano2     = fechaAct.year - 2000
            dia      = arreglo(dia)
            mes      = arreglo(mes)
            ano      = str(ano)
            ano2     = str(ano2)

        except ValueError:

            print("Error: debe ingresar una fecha como string (ej:20240925)")

    else:

        print("opción no valida")

except ValueError:

    print("Error: debe ingresar 1, 0 o 9")



print("Copiandos arhivos actualizados a carpeta Modelos...")

#Mover elementos de Macro Gen a carpeta Modelos
# Me lanzó un PermissionError para acceder a la carpeta CFData, preferí importarlos individualmente
# cont=os.listdir("E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Macros\\Input\\Salida_MacroGen")
# for elem in cont:
#     if elem != "CFData":
#         shutil.copy2("E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Macros\\Input\\Salida_MacroGen\\"+elem, "E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Modelos")

#Mover elementos de Macro Gen a carpeta Modelos
shutil.copytree("E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Macros\\Input\\Salida_MacroGen\\CFData","E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Modelos\\CFData", dirs_exist_ok=True)

shutil.copy2("E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Macros\\Input\\Salida_MacroGen\\Gen_Commit.csv", "E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Modelos\\Gen_Commit.csv")
shutil.copy2("E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Macros\\Input\\Salida_MacroGen\\Gen_FixedLoad.csv", "E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Modelos\\Gen_FixedLoad.csv")
shutil.copy2("E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Macros\\Input\\Salida_MacroGen\\Gen_MinStableLevel.csv", "E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Modelos\\Gen_MinStableLevel.csv")
shutil.copy2("E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Macros\\Input\\Salida_MacroGen\\Gen_Rating.csv", "E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Modelos\\Gen_Rating.csv")
shutil.copy2("E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Macros\\Input\\Salida_MacroGen\\Gen_UnitsOut.csv", "E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Modelos\\Gen_UnitsOut.csv")
print("Arhivos Gen copiados")

#Mover elementos de carpeta Macros//Input a Carpeta Modelos
shutil.copy2("E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Macros\\Input\\Gen_IniGeneration.csv","E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Modelos\\Gen_IniGeneration.csv")
shutil.copy2("E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Macros\\Input\\Gen_IniHoursDown.csv","E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Modelos\\Gen_IniHoursDown.csv")
shutil.copy2("E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Macros\\Input\\Gen_IniHoursUp.csv","E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Modelos\\Gen_IniHoursUp.csv")
shutil.copy2("E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Macros\\Input\\Gen_IniUnits.csv","E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Modelos\\Gen_IniUnits.csv")
shutil.copy2("E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Macros\\Input\\Hydro_InitialVolume.csv","E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Modelos\\Hydro_InitialVolume.csv")
print("Arhivos Cond Ini copiados")

#Mover elementos de carpeta Macros//Output a Carpeta Modelos//Acople_PCP
shutil.copy2("E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Macros\\Output\\Bid_Price_adj.csv","E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Modelos\\Acople_PCP\\Bid_Price_adj.csv")
shutil.copy2("E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Macros\\Output\\Bid_Price_OFF_adj.csv","E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Modelos\\Acople_PCP\\Bid_Price_OFF_adj.csv")
shutil.copy2("E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Macros\\Output\\Bid_Quantity_adj.csv","E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Modelos\\Acople_PCP\\Bid_Quantity_adj.csv")
shutil.copy2("E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Macros\\Output\\Fuel_MaxOfftake48h.csv","E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Modelos\\Acople_PCP\\Fuel_MaxOfftake48h.csv")
shutil.copy2("E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Macros\\Output\\Fuel_PenaltyPrice.csv","E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Modelos\\Acople_PCP\\Fuel_PenaltyPrice.csv")
shutil.copy2("E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Macros\\Output\\Fuel_PenaltyQuantity.csv","E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Modelos\\Acople_PCP\\Fuel_PenaltyQuantity.csv")
shutil.copy2("E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Macros\\Output\\Gen_MarginalLossFactor.csv","E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Modelos\\Acople_PCP\\Gen_MarginalLossFactor.csv")
shutil.copy2("E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Macros\\Output\\Hydro_StoWaterValuesPCP.csv","E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Modelos\\Acople_PCP\\Hydro_StoWaterValuesPCP.csv")
shutil.copy2("E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Macros\\Output\\Nod_Loss.csv","E:\\1-Productivo_PID\\"+ano+"\\PID_"+ano+mes+"\\PID_"+ano+mes+dia+"\\Modelos\\Acople_PCP\\Nod_Loss.csv")
print("Arhivos Process Base copiados")

print("Proceso exitoso")
