from machine import Pin
from utime import sleep
import neopixel
import _thread

# =========================
# CONFIGURACION
# =========================

np = neopixel.NeoPixel(Pin(16), 1)

# Color actual
color_actual = (0, 0, 0)

# =========================
# HILO PARA PARPADEAR
# =========================

def parpadear():

    global color_actual

    while True:

        # Encender
        np[0] = color_actual
        np.write()
        sleep(0.25)

        # Apagar
        np[0] = (0, 0, 0)
        np.write()
        sleep(0.25)

# Iniciar hilo
_thread.start_new_thread(parpadear, ())

# =========================
# MENU PRINCIPAL
# =========================

while True:

    print("Pick a color:")
    print("g = green")
    print("r = red")
    print("b = blue")
    print("y = yellow")
    print("sc = orange")
    print("o = off")

    opc = input("Enter your choice: ")

    if opc == "g":
        color_actual = (0, 255, 0)

    elif opc == "r":
        color_actual = (255, 0, 0)

    elif opc == "b":
        color_actual = (0, 0, 255)

    elif opc == "y":
        color_actual = (255, 140, 0)

    elif opc == "sc":
        color_actual = (255, 50, 0)

    elif opc == "o":
        color_actual = (0, 0, 0)

    else:
        print("Invalid option")