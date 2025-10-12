import os
import struct
import socket
from messaging import ETH_P_CUSTOM
from auxstuff import mac_to_bytes, get_iface_mac

MAX_DATA_SIZE = 1450 
FILE_START = 4
FILE_DATA = 5
FILE_END = 6

def send_file(iface, dst_mac, file_path):
    if not os.path.exists(file_path):
        print("La ruta especificada no existe.")
        return

    src_mac = get_iface_mac(iface)
    if not src_mac:
        print("No se pudo obtener la MAC de la interfaz.")
        return

    if os.path.isfile(file_path):
        send_single_file(iface, dst_mac, file_path, src_mac)
    elif os.path.isdir(file_path):
        for root, _, files in os.walk(file_path):
            for file in files:
                full_path = os.path.join(root, file)
                send_single_file(iface, dst_mac, full_path, src_mac)

def send_single_file(iface, dst_mac, file_path, src_mac):
    file_id = os.path.getsize(file_path) & 0xFFFF
    relative_path = os.path.relpath(file_path).encode('utf-8')  # Enviar ruta relativa
    with open(file_path, 'rb') as f, socket.socket(socket.AF_PACKET, socket.SOCK_RAW) as s:
        s.bind((iface, 0))

        send_frame(s, src_mac, dst_mac, FILE_START, relative_path, file_id)
        print("Inicio de archivo '" + file_path + "' enviado.")

        chunk = f.read(MAX_DATA_SIZE)
        while chunk:
            send_frame(s, src_mac, dst_mac, FILE_DATA, chunk, file_id)
            chunk = f.read(MAX_DATA_SIZE)
        print("Datos del archivo '" + file_path + "' enviados.")

        send_frame(s, src_mac, dst_mac, FILE_END, b'', file_id)
        print("Fin de archivo '" + file_path + "' enviado.")

def send_frame(sock, src_mac, dst_mac, msg_type, data, file_id):
    eth_header = mac_to_bytes(dst_mac) + mac_to_bytes(src_mac) + struct.pack('!H', ETH_P_CUSTOM)
    frame_header = struct.pack('!BH', msg_type, file_id)
    frame = eth_header + frame_header + data
    sock.send(frame)
