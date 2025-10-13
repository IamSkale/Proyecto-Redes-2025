import threading
from messaging import send_message,get_iface_mac, listening
from sendingfiles import send_file
def main():
    iface = "eth0"
    local_mac = get_iface_mac(iface)
    
    listener_thread = threading.Thread(target=listening, args=(iface,), daemon=True)
    listener_thread.start()
    print("Tu MAC es: " + local_mac, flush=True)
    print("\nSelecciona una opción:", flush=True)
    print("1. Enviar mensaje", flush=True)
    print("2. Enviar archivo", flush=True)
    print("3. Salir del chat", flush=True)
    print("4. Enviar mensaje de broadcast", flush=True)
    while True:
        opcion = input("> ").strip()

        if opcion == "1":
            dst_mac = input("MAC destino (ejemplo aa:bb:cc:dd:ee:ff): ").strip()
            mensaje = input("Mensaje a enviar: ")
            send_message(iface, dst_mac, mensaje)
        elif opcion == "2":
            dst_mac = input("MAC destino (ejemplo aa:bb:cc:dd:ee:ff): ").strip()
            file_path = input("Ruta del archivo a enviar: ").strip()
            send_file(iface, dst_mac, file_path) 
        elif opcion == "3":
            print("Saliendo del chat...", flush=True)
            break
        elif opcion == "4":
            mensaje = input("Mensaje de broadcast: ")
            send_message(iface, "ff:ff:ff:ff:ff:ff", mensaje)
        else:
            print("Opción inválida. Intenta de nuevo.", flush=True)

if __name__ == "__main__":
    main()