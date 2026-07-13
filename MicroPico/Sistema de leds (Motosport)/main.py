from machine import Pin
import neopixel
import network
import socket
import time
import _thread

# =========================
# WIFI
# =========================
SSID = "WIFIB2B50A"
PASSWORD = "DUHCQYI6PQHSNGNW"

wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect(SSID, PASSWORD)

print("Conectando WiFi...")

while not wifi.isconnected():
    pass

print("IP:", wifi.ifconfig())

# =========================
# LED
# =========================
np = neopixel.NeoPixel(Pin(16), 1)

led = Pin(2, Pin.OUT)

color_actual = (0, 0, 0)
modo = ""
parpadeando = False

tiempo_inicio = 0
ultimo_evento = time.ticks_ms()

lock = _thread.allocate_lock()

# =========================
# LED LOOP
# =========================
def led_loop():

    global parpadeando, color_actual, modo, tiempo_inicio, ultimo_evento

    while True:

        lock.acquire()

        now = time.ticks_ms()

        # =====================================
        # WATCHDOG 2 MIN SIN EVENTOS
        # =====================================
        if time.ticks_diff(now, ultimo_evento) > 120000:

            parpadeando = False
            modo = ""
            np[0] = (0, 0, 0)
            np.write()

            lock.release()
            time.sleep(0.5)
            continue

        # =====================================
        # AUTO OFF VERDE (5s)
        # =====================================
        if modo == "green":
            if time.ticks_diff(now, tiempo_inicio) > 5000:
                parpadeando = False
                np[0] = (0, 0, 0)
                np.write()
                modo = ""

        if modo == "safety":
            if time.ticks_diff(now, tiempo_inicio) > 700000:
                parpadeando = False
                np[0] = (0, 0, 0)
                np.write()
                modo = ""
        # =====================================
        # PARPADEO
        # =====================================
        if parpadeando:
            np[0] = color_actual
            np.write()
            lock.release()
            time.sleep(0.3)

            lock.acquire()
            np[0] = (0, 0, 0)
            np.write()
            lock.release()
            time.sleep(0.3)

        else:
            lock.release()
            time.sleep(0.1)

_thread.start_new_thread(led_loop, ())

# =========================
# SERVER
# =========================
addr = socket.getaddrinfo("0.0.0.0", 80)[0][-1]
server = socket.socket()
server.bind(addr)
server.listen(1)

print("Servidor listo")

def set_color(color, mode):
    global color_actual, parpadeando, modo, tiempo_inicio, ultimo_evento

    color_actual = color
    parpadeando = True
    modo = mode
    tiempo_inicio = time.ticks_ms()
    ultimo_evento = time.ticks_ms()   # <-- IMPORTANTE
    


while True:

    client, addr = server.accept()
    request = client.recv(1024).decode()

    if "GET /green" in request:
        set_color((0, 255, 0), "green")

    elif "GET /yellow" in request:
        set_color((255, 150, 0), "yellow")

    elif "GET /blue" in request:
        set_color((0, 0, 255), "blue")

    elif "GET /safety" in request:
        set_color((255, 75, 0), "safety")

    elif "GET /pit" in request:
        set_color((0, 150, 255), "pit")

      


    client.send("HTTP/1.1 200 OK\r\n\r\nOK")
    client.close()