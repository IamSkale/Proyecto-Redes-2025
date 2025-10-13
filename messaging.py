import sys
import socket
import struct
import io
import os
from auxstuff import mac_to_bytes, bytes_to_mac, get_iface_mac

sys.stdout = io.TextIOWrapper(sys.stdout.detach(), encoding='utf-8')

ETH_P_ALL = 0x0003 
ETH_P_CUSTOM = 0x88B5  
MAX_DATA_SIZE = 1450

FILE_START = 4
FILE_DATA = 5
FILE_END = 6

def send_message(iface, dst_mac, message):
    src_mac = get_iface_mac(iface)
    if not src_mac:
        print("No se pudo obtener la MAC de la interfaz.", flush=True)
        return

    eth_header = mac_to_bytes(dst_mac) + mac_to_bytes(src_mac) + struct.pack('!H', ETH_P_CUSTOM)
    payload = message.encode('utf-8')
    frame = eth_header + payload

    with socket.socket(socket.AF_PACKET, socket.SOCK_RAW) as s:
        s.bind((iface, 0))
        s.send(frame)

def listening(iface):
    local_mac = get_iface_mac(iface)  
    file_transfer = {} 

    with socket.socket(socket.AF_PACKET, socket.SOCK_RAW, socket.ntohs(ETH_P_CUSTOM)) as s:
        s.bind((iface, 0))
        while True:
            packet = s.recv(2048)
            dst_mac = bytes_to_mac(packet[0:6])
            src_mac = bytes_to_mac(packet[6:12])
            eth_type = struct.unpack('!H', packet[12:14])[0]

            if src_mac == local_mac:
                continue

            if eth_type == ETH_P_CUSTOM and (dst_mac == local_mac or dst_mac == "ff:ff:ff:ff:ff:ff"):
                msg_type, file_id = struct.unpack('!BH', packet[14:17])
                payload = packet[17:]

                if msg_type == FILE_START:
                    relative_path = payload.decode('utf-8', errors='replace')
                    file_transfer[file_id] = {
                        "file_name": relative_path,
                        "data": b""
                    }
                    print(src_mac + " envía el archivo: '" + relative_path + "'", flush=True)

                elif msg_type == FILE_DATA and file_id in file_transfer:
                    file_transfer[file_id]["data"] += payload

                elif msg_type == FILE_END and file_id in file_transfer:
                    relative_path = file_transfer[file_id]["file_name"]
                    file_data = file_transfer[file_id]["data"]
                    save_path = os.path.join(os.getcwd(), relative_path)
                    os.makedirs(os.path.dirname(save_path), exist_ok=True)  # Crea directorios si no existen
                    with open(save_path, 'wb') as f:
                        f.write(file_data)
                    print("Archivo '" + relative_path + "' recibido y guardado en '" + save_path + "'"+ "\n> ", end='', flush=True)
                    del file_transfer[file_id]

                else:
                    payload = packet[14:].decode('utf-8', errors='replace')

                    if payload.startswith("NEW_CLIENT:"):
                        new_mac = payload[11:]
                        print("Nuevo cliente detectado con MAC: " + new_mac+ "\n> ", end='', flush=True)
                    elif payload == "DISCOVER_MACS":
                        send_message(iface, src_mac, "MAC:" + local_mac)
                    elif payload.startswith("MAC:"):
                        mac = payload[4:]
                        print("Cliente encontrado con MAC: " + mac, flush=True)
                    else:
                        print(src_mac + ": " + payload + "\n> ", end='', flush=True)


