import machine
import time
import math

# Usamos el pin que te funcionó en la prueba anterior
PIN_LED = 2  

# Configuramos el pin para usar PWM (Control de brillo)
# Fijamos una frecuencia de 1000Hz para que no parpadee a la vista
led_pwm = machine.PWM(machine.Pin(PIN_LED), freq=1000)

print("--- Iniciando Efecto Respiración en Freenove ---")

t = 0
while True:
    # Usamos la función seno para crear una curva suave de subida y bajada
    # math.sin(t) nos da un valor entre -1 y 1. 
    # Lo sumamos 1 y dividimos entre 2 para que cambie entre 0 y 1.
    factor_brillo = (math.sin(t) + 1) / 2
    
    # El ciclo de trabajo (duty cycle) en MicroPython va de 0 (apagado) a 1023 (brillo máximo)
    duty = int(factor_brillo * 1023)
    
    # Aplicamos el brillo al LED
    duty_fn = getattr(led_pwm, "duty", None)
    if duty_fn is not None:
        duty_fn(duty)
    else:
        led_pwm.duty_u16(duty << 6)

    # Avanzamos el "tiempo" de la onda. 
    # Si quieres que respire más rápido, aumenta este número (ej. 0.1)
    t += 0.05
    
    # Una pequeña pausa para que el efecto sea fluido
    time.sleep(0.02)