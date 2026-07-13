import machine
import time

# En las placas Freenove WROOM, el LED suele estar en el GPIO 2 o en el GPIO 8.
# Si al correrlo no ves luz, cambia este número por un 8 o un 4.
PIN_LED = 2  

# Configurar el pin como salida digital normal
led = machine.Pin(PIN_LED, machine.Pin.OUT)

print("--- Ejecutando Secuencia de Emergencia SOS ---")

def parpadeo(duracion, repeticiones):
    for _ in range(repeticiones):
        led.value(1)  # Enciende el LED
        time.sleep(duracion)
        led.value(0)  # Apaga el LED
        time.sleep(duracion)

while True:
    print("Enviando señal...")
    
    # 3 parpadeos cortos (S)
    parpadeo(0.2, 3)
    time.sleep(0.2)
    
    # 3 parpadeos largos (O)
    parpadeo(0.6, 3)
    time.sleep(0.2)
    
    # 3 parpadeos cortos (S)
    parpadeo(0.2, 3)
    
    # Esperar 3 segundos antes de repetir el ciclo SOS
    print("Ciclo completo. Esperando...")
    time.sleep(3)