# Nexusgame - API RESTful

API RESTful desarrollada con **Django** y **Django REST Framework (DRF)** conectada a una base de datos **MySQL/MariaDB** para la gestión de plataformas, videojuegos con imágenes y solicitudes de intercambio o venta.

## Requisitos previos

* Python 3.10 o superior
* MySQL / MariaDB (XAMPP)
* Dependencias de Python (`Django`, `djangorestframework`, `mysqlclient`, `Pillow`)

## Instalación y ejecución

1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/Leevan22/Nexusgame.git](https://github.com/Leevan22/Nexusgame.git)
   cd Nexusgame

2. Instalar dependencias: pip install -r requirements.txt

3.Configurar la base de datos:

Iniciar el servicio MySQL en XAMPP.

Verificar que la base de datos configurada en Nexusgame/settings.py exista en MySQL.

Aplicar migraciones y crear un usuario administrador:


python manage.py migrate
python manage.py createsuperuser

python manage.py runserver


4.Autenticación
Todos los endpoints del CRUD requieren autenticación mediante Token.

Obtener el token enviando credenciales por POST a /api/token/:

JSON
{
    "username": "superusuario",
    "password": "password"
}

Incluir el token recibido en el encabezado (Header) de cada petición:

Plaintext
Authorization: Token <tu_token_aqui>