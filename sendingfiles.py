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
    if not os.path.isfile(file_path):
        print("El archivo especificado no existe.")
        return

    src_mac = get_iface_mac(iface)
    if not src_mac:
        print("No se pudo obtener la MAC de la interfaz.")
        return

    file_id = os.path.getsize(file_path) & 0xFFFF 
    file_name = os.path.basename(file_path).encode('utf-8')

    with open(file_path, 'rb') as f, socket.socket(socket.AF_PACKET, socket.SOCK_RAW) as s:
        s.bind((iface, 0))

        send_frame(s, src_mac, dst_mac, FILE_START, file_name, file_id)
        print("Inicio de archivo enviado.")

        chunk = f.read(MAX_DATA_SIZE)
        while chunk:
            send_frame(s, src_mac, dst_mac, FILE_DATA, chunk, file_id)
            chunk = f.read(MAX_DATA_SIZE)
        print("Datos del archivo enviados.")

        send_frame(s, src_mac, dst_mac, FILE_END, b'', file_id)
        print("Fin de archivo enviado.")

def send_frame(sock, src_mac, dst_mac, msg_type, data, file_id):
    eth_header = mac_to_bytes(dst_mac) + mac_to_bytes(src_mac) + struct.pack('!H', ETH_P_CUSTOM)
    frame_header = struct.pack('!BH', msg_type, file_id)
    frame = eth_header + frame_header + data
    sock.send(frame)
