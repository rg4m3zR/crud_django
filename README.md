# ?? Gestión de Productos con Django

Aplicación web CRUD completa para gestionar productos, desarrollada con Django 6.0.

## ?? Características

- ? **CRUD Completo**: Crear, Leer, Actualizar y Eliminar productos
- ? **Interfaz Amigable**: Diseño limpio y responsive
- ? **Validación de Datos**: Formularios con validación integrada
- ? **Panel de Administración**: Gestión avanzada con Django Admin
- ? **Base de Datos SQLite**: No requiere configuración adicional

## ??? Tecnologías Utilizadas

- **Python 3.12**
- **Django 6.0.2**
- **SQLite3** (base de datos)
- **HTML5 + CSS3**
- **Postman** (para pruebas)

## ?? Estructura del Proyecto
crud_django/
+-- mi_tienda/ # Configuración principal del proyecto
¦ +-- init.py
¦ +-- settings.py # Configuración de Django
¦ +-- urls.py # URLs principales
¦ +-- ...
+-- productos/ # Aplicación de productos
¦ +-- migrations/ # Migraciones de base de datos
¦ +-- templates/ # Plantillas HTML
¦ ¦ +-- productos/
¦ ¦ +-- producto_list.html
¦ ¦ +-- producto_detail.html
¦ ¦ +-- producto_form.html
¦ ¦ +-- producto_confirm_delete.html
¦ +-- init.py
¦ +-- admin.py # Configuración del panel admin
¦ +-- apps.py
¦ +-- models.py # Modelo Producto
¦ +-- views.py # Vistas basadas en clases
¦ +-- urls.py # URLs de la aplicación
+-- venv/ # Entorno virtual
+-- db.sqlite3 # Base de datos
+-- manage.py # Script de administración
+-- README.md # Este archivo

## ?? Instalación y Configuración

### 1. Clonar el repositorio

```bash
git clone [https://github.com/rg4m3zR/crud_django.git]
```
cd crud_django

### 2. Crear y activar el entorno virtual

# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate

### 3. Instalar dependencias

pip install django

### 4. Configurar bases de datos

python manage.py makemigrations productos
python manage.py migrate

### 5. (Opcional) Crear superusuario

python manage.py createsuperuser

### 6. Ejecutar servidor

python manage.py runserver

### 7. Acceder a la aplicación

 - Abre tu navegador en: http://127.0.0.1:8000/
 - Para el panel admin: http://127.0.0.1:8000/admin/
 
## ?? Estructura del Proyecto

crud_django/
+-- mi_tienda/               # Configuración principal
+-- productos/              # Aplicación de productos
+-- venv/                  # Entorno virtual (local)
+-- db.sqlite3            # Base de datos (local)
+-- manage.py             # Script de administración
+-- README.md             # Este archivo

 
### Autor

Richard Gamez - Desarrollo del CRUD completo con Django

## ?? Licencia

Este proyecto está bajo la Licencia MIT.

