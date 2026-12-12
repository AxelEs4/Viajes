# 🌍 Sistema de Gestión de Agencia de Viajes ("Viajes Aventura")

Aplicación de consola (CLI) desarrollada en **Python** para la gestión integral de una agencia de viajes. Permite administrar destinos turísticos, paquetes personalizados (con relación de múltiples destinos por paquete), usuarios con control de roles (Administradores y Clientes) y el ciclo completo de reservas con control de cupos.

## 📂 Estructura del Proyecto

El proyecto está organizado bajo una arquitectura en capas para separar la lógica de negocio, el acceso a datos y la interfaz de usuario:

```text
Viajes/
├── DAO/                        # Data Access Objects (Persistencia y consultas SQL)
│   ├── Conexion.py             # Gestión de conexión MySQL (pymysql, DictCursor, transacciones)
│   ├── CRUDDestinos.py         # Operaciones CRUD de destinos y recálculo de costos
│   ├── CRUDPaqueteDestino.py   # Gestión de tabla intermedia (Paquetes <-> Destinos)
│   ├── CRUDPaqueteTuristico.py # Operaciones CRUD de paquetes turísticos
│   ├── CRUDReservas.py         # Operaciones CRUD de reservas con control transaccional de cupos
│   └── CRUDUsuario.py          # Gestión de usuarios y encriptación de contraseñas (bcrypt)
├── DTO/                        # Data Transfer Objects (Modelos de dominio)
│   ├── Usuario.py              # Clase base de usuario
│   ├── Admin.py                # Modelo de rol Administrador (hereda de Usuario)
│   ├── Cliente.py              # Modelo de rol Cliente (hereda de Usuario)
│   ├── Destinos.py             # Entidad Destino
│   ├── PaqueteTuristico.py     # Entidad Paquete Turístico
│   ├── PaquetesDestino.py      # Entidad asociativa Paquete-Destino
│   └── Reservas.py             # Entidad Reserva
├── UI/                         # User Interface (Menús interactivos en consola)
│   ├── DestinoMenu.py          # Interfaz de gestión de destinos
│   ├── PaqueteTuristicoMenu.py # Interfaz de armado y consulta de paquetes
│   ├── ReservasMenu.py         # Interfaz de creación, historial y cancelación de reservas
│   └── UsuarioMenu.py          # Interfaz de registro, login y administración de usuarios
├── Utils/                      # Utilidades transversales
│   └── Validaciones.py         # Validación de entradas (correos, contraseñas, fechas, cupos, etc.)
├── main.py                     # Punto de entrada principal de la aplicación
├── seed_admin.py               # Script de inicialización (Seeding) del usuario Administrador
├── viajesaventura.sql          # Script SQL para crear la base de datos y sus tablas
└── requerimientos.txt          # Dependencias del proyecto
```

## 📋 Requisitos Previos

Antes de ejecutar el sistema, asegúrate de contar con:

* **Python:** Versión `3.10` o superior.
* **Sistema Operativo:** Windows (la limpieza de pantalla en consola utiliza `os.system("cls")`).
* **Motor de Base de Datos:** MySQL 8.0+ / MariaDB.
* **Dependencias de Python:** Listadas en `requerimientos.txt` (`pymysql`, `bcrypt`, `requests`, `pwinput`, `mysql-connector-python`).

## 🚀 Instalación e Instrucciones de Uso

### 1. Preparar el entorno e instalar dependencias

Ubícate en la carpeta raíz del proyecto desde tu terminal y ejecuta:

# Instalar las dependencias del proyecto
pip install -r requerimientos.txt
```

### 2. Configurar la Base de Datos

1. Crea una base de datos llamada **`viajesaventura`** en tu servidor MySQL (phpMyAdmin, MySQL Workbench o terminal).
2. Importa y ejecuta el archivo **`viajesaventura.sql`** para generar las 5 tablas (`usuarios`, `destinos`, `paquetes_turisticos`, `paquete_destino`, `reservas`) junto con sus llaves foráneas y restricciones.
3. Asegúrate de que el usuario de base de datos configurado en los archivos `DAO/CRUD*.py` (`user="userempresa"`, `host="localhost"`, `db="viajesaventura"`) exista y tenga permisos en tu servidor local, o ajusta las credenciales según tu entorno.

### 3. Ejecutar la Aplicación y Crear el Administrador Semilla

Inicia el sistema principal desde la raíz del proyecto:

```bash
python main.py
```

* **Primera ejecución (Administrador Semilla):** Al iniciar `main.py`, el sistema verifica automáticamente si existe al menos un usuario con rol `ADMIN`. Si no existe ninguno, ejecutará automáticamente **`seed_admin.py`** para que definas de forma segura (sin mostrar texto en pantalla) la contraseña del administrador inicial (`admin` / `admin@viajesaventura.local`).
* *Nota:* También puedes ejecutar `python seed_admin.py` de forma manual antes de iniciar el programa. Una vez creado, podrás modificar sus credenciales sin que el sistema vuelva a solicitar la semilla.

### 4. Flujo de Uso Típico

* **Como Administrador (`ADMIN`):**
  1. Inicia sesión con el usuario `admin` y la contraseña definida en la semilla.
  2. **Usuarios:** Registra nuevos administradores o clientes, busca por correo, modifica datos o elimina cuentas (con protección para no eliminar la propia sesión activa).
  3. **Destinos:** Crea, edita o elimina destinos turísticos indicando su costo base y disponibilidad.
  4. **Paquetes Turísticos:** Arma paquetes definiendo fechas, cupos y asociando **al menos dos destinos distintos disponibles**. El costo total del paquete se calcula automáticamente sumando el costo base de sus destinos.
  5. **Reservas:** Consulta todas las reservas del sistema, registra reservas para clientes, modifica cantidades/estados o elimina registros.

* **Como Cliente (`CLIENTE`):**
  1. Regístrate desde el menú principal (se asigna el rol `CLIENTE` automáticamente).
  2. Consulta el catálogo de destinos y paquetes turísticos disponibles (con cupos y fechas vigentes).
  3. Solicita una reserva indicando el paquete y la cantidad de personas, revisa tu historial o cancela reservas confirmadas (lo cual devuelve automáticamente los cupos al paquete).

## 🧠 Decisiones Técnicas y Arquitectura

### 1. Patrón Arquitectónico DAO + DTO
* **Decisión:** Separar el acceso a datos (`DAO`) de los modelos de dominio (`DTO`) y de los menús interactivos (`UI`).
* **Justificación:** Permite mantener el código modular, facilita la depuración y evita mezclar sentencias SQL con la lógica de presentación en consola.

### 2. Herencia y Polimorfismo en Usuarios
* **Decisión:** Crear la clase base `Usuario` (`DTO/Usuario.py`) y extenderla en `Administrador` (`DTO/Admin.py`) y `Cliente` (`DTO/Cliente.py`).
* **Justificación:** Reutiliza atributos comunes y permite diferenciar permisos y menús dinámicamente según el rol autenticado.

### 3. Seguridad y Protección de Credenciales
* **Decisión:** Utilizar `bcrypt` para almacenar únicamente el *hash* de las contraseñas en la base de datos (`clave_hash`), `getpass` para ocultar la escritura de contraseñas en consola, y un script `seed_admin.py` para el alta del primer administrador.
* **Justificación:** Evita almacenar contraseñas en texto plano, protege la privacidad al escribir en terminal e impide que cualquier usuario se registre como administrador desde el menú público.

### 4. Integridad Transaccional y Reglas de Negocio en BD
* **Decisión:** Configurar `autocommit=False` en `DAO/Conexion.py`, usar bloqueos `SELECT ... FOR UPDATE` en `DAO/CRUDReservas.py` y recalcular automáticamente `costo_total` al modificar destinos o relaciones `paquete_destino`.
* **Justificación:** Garantiza consistencia en los cupos disponibles (evitando sobreventas), devuelve cupos automáticamente al cancelar/eliminar reservas y mantiene los precios de los paquetes siempre sincronizados.

### 5. Centralización de Validaciones
* **Decisión:** Concentrar todas las reglas en `Utils/Validaciones.py` (nombres con letras y espacios, contraseñas de mínimo 8 caracteres con mayúscula, minúscula y número, teléfonos de 8 dígitos, fechas no pasadas y mínimo 2 destinos por paquete).
* **Justificación:** Asegura que los datos sean válidos tanto en la interfaz de usuario como antes de llegar a la base de datos.

## 🤖 Uso de Inteligencia Artificial en el Desarrollo

Durante la construcción de este proyecto se utilizó **GitHub Copilot** como herramienta de apoyo al desarrollo, siguiendo un flujo de trabajo estructurado y supervisado:

1. **Diseño Base Manual:** Toda la arquitectura del proyecto, la estructura de carpetas (`DAO`, `DTO`, `UI`, `Utils`), las clases modelo (`DTO`) y el menú completo de usuarios (`UI/UsuarioMenu.py`) fueron diseñados y desarrollados manualmente como referencia base.
2. **Asistencia con Copilot:** A partir de la estructura y convenciones establecidas en el módulo de usuarios y las clases base, se utilizó la IA de Copilot para agilizar la implementación de los demás menús (`DestinoMenu.py`, `PaqueteTuristicoMenu.py`, `ReservasMenu.py`) y sus respectivos módulos CRUD en la capa `DAO`.
3. **Revisión, Refinamiento y Seguridad:** Cada archivo generado o asistido por la IA fue **revisado y completado manualmente** para asegurar su correcto funcionamiento, incorporando:
   * Mensajes más claros y amigables para el usuario en consola.
   * Protección de credenciales y validaciones estrictas de entrada.
   * Manejo robusto de errores y excepciones (`try/except`, `rollback` en transacciones y validaciones de estado) para evitar cierres inesperados del programa.