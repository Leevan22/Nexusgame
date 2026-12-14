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



## Documentación de Endpoints

| Recurso | Método | Endpoint | Descripción | Códigos HTTP |
| :--- | :--- | :--- | :--- | :--- |
| **Autenticación** | `POST` | `/api/token/` | Genera el token de acceso con usuario y contraseña | `200`, `400` |
| **Plataformas** | `GET` | `/api/plataformas/` | Lista todas las plataformas registradas | `200`, `401` |
| **Plataformas** | `POST` | `/api/plataformas/` | Crea una nueva plataforma | `201`, `400`, `401` |
| **Plataformas** | `GET` / `PUT` / `DELETE` | `/api/plataformas/<id>/` | Consulta, actualiza o elimina una plataforma por ID | `200`, `204`, `400`, `404` |
| **Videojuegos** | `GET` | `/api/videojuegos/` | Lista todos los videojuegos disponibles | `200`, `401` |
| **Videojuegos** | `POST` | `/api/videojuegos/` | Crea un videojuego (soporta subida de imagen vía `multipart/form-data`) | `201`, `400`, `401` |
| **Videojuegos** | `GET` / `PUT` / `DELETE` | `/api/videojuegos/<id>/` | Consulta, actualiza o elimina un videojuego por ID | `200`, `204`, `400`, `404` |
| **Solicitudes** | `GET` | `/api/solicitudes/` | Lista todas las solicitudes registradas | `200`, `401` |
| **Solicitudes** | `POST` | `/api/solicitudes/` | Crea una nueva solicitud asociada a un videojuego | `201`, `400`, `401` |
| **Solicitudes** | `GET` / `PUT` / `DELETE` | `/api/solicitudes/<id>/` | Consulta, actualiza o elimina una solicitud por ID | `200`, `204`, `400`, `404` |