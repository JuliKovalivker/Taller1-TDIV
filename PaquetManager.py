from scapy.all import *

ip_destino = "142.251.128.78"

puerto_destino = 80

puerto_origen = 4000

# Creamos el paquete
udp_packet = IP(dst=ip_destino) / UDP(sport=puerto_origen, dport=puerto_destino) / Raw(load="nuestra info") #Armemos nuestro paquete. Para agregarle payload, le agregamos /RAW(load="nuestra info")

udp_packet.show() # Inspeccionamos el paquete antes de mandarlo

# Mandamos el paquete
send(udp_packet)

