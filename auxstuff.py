def mac_to_bytes(mac_str):
    """Convierte una dirección MAC en formato string a bytes."""
    return bytes.fromhex(mac_str.replace(':', ''))

def bytes_to_mac(mac_bytes):
    """Convierte una dirección MAC en formato bytes a string."""
    return ':'.join('{:02x}'.format(b) for b in mac_bytes)

def get_iface_mac(iface):
    """Obtiene la dirección MAC de la interfaz especificada."""
    try:
        with open('/sys/class/net/' + iface + '/address') as f:
            return f.read().strip()
    except FileNotFoundError:
        print("No se encontró la interfaz " + iface + ".", flush=True)
        return None
