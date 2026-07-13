import socket
import requests
from f1_2020_telemetry.packets import unpack_udp_packet

ESP32_IP = "192.168.0.31"

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("0.0.0.0", 20777))

print("Esperando telemetria F1 2020...")

ultimo_estado = None

while True:

    data, addr = sock.recvfrom(2048)

    try:
        packet = unpack_udp_packet(data)

        # =========================
        # SESSION
        # =========================
        if packet.header.packetId == 1:

            sc = packet.safetyCarStatus

            if sc == 1:
                if ultimo_estado != "safety":
                    print("SAFETY CAR")
                    requests.get(f"http://{ESP32_IP}/safety")
                    ultimo_estado = "safety"

            elif sc == 2:
                if ultimo_estado != "vsc":
                    print("VSC")
                    requests.get(f"http://{ESP32_IP}/yellow")
                    ultimo_estado = "vsc"

            else:

                zones = sum(1 for z in packet.marshalZones if z.zoneFlag == 3)

                if zones > 0:
                    if ultimo_estado != "yellow":
                        print("YELLOW")
                        requests.get(f"http://{ESP32_IP}/yellow")
                        ultimo_estado = "yellow"
                else:
                    if ultimo_estado != "green":
                        print("GREEN")
                        requests.get(f"http://{ESP32_IP}/green")
                        ultimo_estado = "green"

        # =========================
        # PIT
        # =========================
        elif packet.header.packetId == 2:

            player = packet.lapData[packet.header.playerCarIndex]

            if player.pitStatus in [1, 2]:
                if ultimo_estado != "pit":
                    print("PIT")
                    requests.get(f"http://{ESP32_IP}/pit")
                    ultimo_estado = "pit"

        # =========================
        # BLUE FLAG
        # =========================
        elif packet.header.packetId == 7:

            player = packet.carStatusData[packet.header.playerCarIndex]

            if player.vehicleFiaFlags == 2:
                if ultimo_estado != "blue":
                    print("BLUE FLAG")
                    requests.get(f"http://{ESP32_IP}/blue")
                    ultimo_estado = "blue"

    except Exception as e:
        print("Error:", e)