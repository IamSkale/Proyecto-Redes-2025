# Usar la imagen base Ubuntu 14.04
FROM ubuntu:14.04

# Actualizar el sistema e instalar Python 3 y pip
RUN apt-get update && apt-get install -y python3 python3-pip

# Definir el comando por defecto para entrar a bash (opcional)
CMD ["/bin/bash"]
