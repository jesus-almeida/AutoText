import pyautogui as pg
import time

mensajesCantidad = int(input('Cuantos mensajes: '))
mensaje = input('Mensaje: ')
print(" ") # BUSCAR LA MANERA DE MEJORAR ESTE SALTO DE LINEA !!! 
print("Los mensajes seran enviados en 3 segundos.")
print("1...")
time.sleep(1)
print("2...") # BUSCAR COMO OPTIMIZAR EL TIEMPO DE ESPERA !!!
time.sleep(1)
print("3...")
time.sleep(1)
print("Enviando mensajes...")

for i in range(mensajesCantidad):
    pg.write(f'{mensaje}')
    pg.press('enter')

print("Mensajes enviados!")
