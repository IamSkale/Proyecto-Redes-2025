# Link-Chat-2025
Proyecto de redes de:
Diego Hernandez Rodriguez C311
Fabian A. Almeida Martinez C311

Para correr el proyecto es necesario abrir la consola en la carpeta del proyecto y ejecutar lo siguientes comandos en el orden que aparecen:

. Docker Build nombre_imagen 
Para crear una imagen de ubuntu, que con el dockerfile de la carpeta se instala python 3, y ahi correr el proyecto.

Luego por cada container que quieras abrir debes ejecutar lo siguiente:

. Docker run -it nombre_imagen (Lo cual abre una terminal interactiva para ese container)

Desde una terminal externa, abierta en la misma carpeta debes correr:
. Docker cp nombre_archivo nombre_container:home/nombre_archivo (Por cada archivo de extension .py de la carpeta)

Desde la terminal de cada container de nuevo corres:
. sudo python3 main.py (sudo porque los sockets requieren permiso de administrador para correr)

Y asi tendrias una persona activa por cada container.
