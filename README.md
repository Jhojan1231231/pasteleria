# Dulce Encanto - Pastelería

Aplicación web desarrollada con Django para administrar una pastelería. Permite visualizar productos, gestionar encargos, controlar el stock y consultar información mediante una API REST.

## Integrantes

- Jhojan Mina P.

## URL del proyecto

- **Aplicación web:** https://jhojan.pythonanywhere.com/
- **Panel administrativo:** https://jhojan.pythonanywhere.com/admin/
- **API REST:** https://jhojan.pythonanywhere.com/api/

La aplicación se encuentra desplegada y disponible públicamente mediante HTTPS.

## Funcionalidades

- Catálogo público de productos.
- Búsqueda por nombre y filtro por línea.
- Visualización de detalles y fotografías.
- Registro e inicio de sesión de usuarios.
- Creación y consulta de encargos asociados a cada usuario.
- Protección de los encargos para evitar accesos entre clientes.
- Validación de datos y fechas de retiro.
- Control automático del stock.
- Comprobantes con código único.
- Administración de productos, líneas y encargos desde Django Admin.
- API REST pública para consultar líneas y productos.
- API privada con autenticación JWT para gestionar encargos.
- Permisos diferenciados para clientes y personal de la pastelería.

## Tecnologías utilizadas

- Python
- Django
- Django REST Framework
- Simple JWT
- SQLite
- HTML y CSS
- Git y GitHub
- PythonAnywhere (despliegue)

## Instalación local

1. Clonar o descargar el repositorio.

2. Crear un entorno virtual:

  python -m venv .venv

3. Activar el entorno virtual en Windows:

.venv\Scripts\activate

4. Instalar las dependencias:

pip install -r requirements.txt

5. Ejecutar las migraciones:

python manage.py migrate

6. Iniciar el servidor:

python manage.py runserver

7. Abrir en el navegador:

http://127.0.0.1:8000/

## Administración

El panel administrativo se encuentra en:

`http://127.0.0.1:8000/admin/`

Se debe utilizar una cuenta con permisos de administrador.

## Usuarios de prueba

Contraseña de las cuentas de prueba: `Inacap.2026`

| Usuario | Perfil | Permisos |
|---|---|---|
| admin | Administrador | Superusuario y acceso administrativo |
| cocina | Personal de cocina | Usuario staff y grupo Cocina |
| cliente1 | Cliente | Acceso a sus propios encargos |
| cliente2 | Cliente | Acceso a sus propios encargos |

## API REST

La API se encuentra disponible en:

`https://jhojan.pythonanywhere.com/api/`

### API pública

Estas rutas permiten consultar información sin autenticación.

| Método | Endpoint | Descripción | Token |
|---|---|---|---|
| GET | `/api/lineas/` | Lista las líneas de productos. | No |
| GET | `/api/productos/` | Lista los productos disponibles. | No |
| GET | `/api/productos/<id>/` | Consulta el detalle de un producto disponible. | No |

La lista de productos permite utilizar los siguientes filtros:

- `?linea=1`: filtra por identificador de línea.
- `?buscar=torta`: busca productos por nombre.
- Ambos filtros se pueden combinar.

Ejemplo:

`https://jhojan.pythonanywhere.com/api/productos/?linea=1&buscar=torta`

### Autenticación JWT

| Método | Endpoint | Descripción | Token |
|---|---|---|---|
| POST | `/api/token/` | Obtiene un token de acceso y uno de actualización. | No |
| POST | `/api/token/refresh/` | Obtiene un nuevo token de acceso. | Refresh |

Los tokens de acceso tienen una duración máxima de 30 minutos.

### API privada

Estas rutas requieren autenticación mediante JWT.

| Método | Endpoint | Descripción | Token |
|---|---|---|---|
| GET | `/api/encargos/` | Lista los encargos del usuario autenticado. | Sí |
| POST | `/api/encargos/` | Crea un encargo asociado al usuario autenticado. | Sí |
| GET | `/api/encargos/<id>/` | Consulta un encargo propio. | Sí |
| PATCH | `/api/productos/<id>/` | Modifica información de un producto. Solo personal autorizado. | Sí, staff |

Los usuarios clientes solo pueden consultar sus propios encargos. El personal autorizado (staff), como administración y cocina, puede modificar productos.

No se permite eliminar productos ni encargos mediante la API.

### Ejemplo de solicitud para crear un encargo

**Endpoint:**

`POST /api/encargos/`

**Encabezado:**

`Authorization: Bearer <access_token>`

**Cuerpo JSON:**

```json
{
    "producto": 1,
    "fecha_retiro": "2027-01-15",
    "cantidad": 1
}
```

La API valida la fecha de retiro, la cantidad solicitada y el stock disponible antes de registrar el encargo. El usuario se obtiene automáticamente a partir del token JWT.

## Base de datos y archivos

El proyecto utiliza SQLite para almacenar la información y la carpeta `media/` para guardar las fotografías de los productos.

Los archivos estáticos utilizados por la aplicación se recopilan en `staticfiles/` para su publicación en el entorno de producción.

## Despliegue

La aplicación está desplegada en PythonAnywhere.

Configuraciones principales de producción:

- `DEBUG=False`.
- `SECRET_KEY` configurada mediante variables de entorno.
- `ALLOWED_HOSTS` configurado para el dominio de producción.
- HTTPS habilitado.
- Cookies de sesión y CSRF seguras.
- Archivos estáticos y multimedia configurados para producción.

Las variables de entorno y las claves privadas de producción no se incluyen en el repositorio.