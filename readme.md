# Sistema de Gestión de Tareas (PFO 2)
Alumno: Torcello Eduardo Jose
Materia: Programacion en Redes

Este proyecto es una API REST construida con Flask que permite el registro y autenticación de usuarios utilizando una base de datos SQLite con contraseñas hasheadas.

--------------------------------------------------

## Requisitos Previos

- Python 3.x  
- Pip  

--------------------------------------------------

## Instalación

1. Descargar o clonar este repositorio  
2. Instalar dependencias:

pip install flask werkzeug
pip install requests   

--------------------------------------------------

## Ejecución del Servidor

Ejecutar en terminal:

python servidor.py

El servidor se inicia en:

http://127.0.0.1:5000

--------------------------------------------------

## Endpoints de la API

### Registro de Usuarios

POST /registro

Permite registrar un nuevo usuario.

Formato JSON esperado:

{
  "usuario": "admin",
  "contrasenia": "1234"
}

También acepta datos enviados desde formularios HTML.

--------------------------------------------------

### Inicio de Sesión

POST /login

Verifica las credenciales del usuario.

Comportamiento:

- Si es correcto → redirige a /tareas  
- Si es incorrecto → muestra alerta y vuelve al login  

--------------------------------------------------

### Gestión de Tareas

GET /tareas

Muestra una página HTML de bienvenida.

--------------------------------------------------

## Cliente de Prueba

Se implementaron vistas HTML simples para facilitar pruebas:

### Login
http://127.0.0.1:5000/

Permite ingresar usuario y contraseña.

### Panel de Administración
http://127.0.0.1:5000/admin

Permite:

- Crear usuarios  
- Ver usuarios registrados  
- Ver contraseñas hasheadas (solo con fines educativos)  

--------------------------------------------------

## Prueba con curl

Ejemplo de registro:

curl -X POST http://127.0.0.1:5000/registro -H "Content-Type: application/json" -d "{\"usuario\":\"admin\",\"contrasenia\":\"1234\"}"

--------------------------------------------------

## Base de Datos

Motor: SQLite  
Archivo: gestion_tareas.db  

Tabla: usuarios

Campos:

- id (INTEGER, clave primaria)  
- usuario (TEXT, único)  
- password_hash (TEXT)  

--------------------------------------------------

## Seguridad

Las contraseñas:

- No se almacenan en texto plano  
- Se almacenan mediante hashing  
- Se validan con check_password_hash  

--------------------------------------------------

## Respuestas Conceptuales

¿Por qué hashear contraseñas?

Porque evita almacenar contraseñas en texto plano. En caso de que la base de datos sea comprometida, las contraseñas no pueden obtenerse directamente.

--------------------------------------------------

Ventajas de SQLite

- No requiere servidor  
- Fácil de usar  
- Ligero  
- Portable  
- Ideal para proyectos pequeños  

--------------------------------------------------

## GitHub Pages

GitHub Pages no permite ejecutar aplicaciones Flask.  
Se utiliza únicamente para mostrar documentación del proyecto.

--------------------------------------------------

## Observaciones

- El sistema combina API REST con formularios HTML para facilitar pruebas  
- Los hashes se muestran solo con fines educativos  
- No se implementa manejo de sesiones  

--------------------------------------------------

## Estado del Proyecto

- Registro de usuarios OK  
- Login funcional OK  
- Base de datos SQLite OK  
- Hash de contraseñas OK  
- Interfaz de prueba OK  

## Pruebas por consola
Inicio: 
Se ejecuta servidor.py ; cliente_prompt.py en terminales separados.
Caso: Login con usuario inexistente
Objetivo: Verificar que el sistema rechaza credenciales inválidas

Entrada:
usuario: pepe
password: 123

Acción:
Se ejecuta opción 2 (login) en cliente_consola

Resultado esperado:
Status: 401
Respuesta:  {'mensaje': 'Datos incorrectos'}

Resultado obtenido:
Status: 401
Respuesta: {'mensaje': 'Datos incorrectos'}

Estado: OK

Caso: Registro de usuario nuevo
Objetivo: Verificar alta de usuario

Entrada:
usuario: edu
password: 123

Acción:
Opción 1 (registro)

Resultado esperado:
Status: 201
Respuesta:  {'mensaje': 'Usuario registrado con éxito'}

Estado: OK

Caso: Registro de usuario existente
Objetivo: Validar restricción UNIQUE

Entrada:
usuario: edu
password: 123

Acción:
Registrar nuevamente

Resultado esperado:
Status: 409
Respuesta: {'mensaje': 'El usuario ya existe'}

Estado: OK

Caso: Registro con password vacío
Objetivo: Validar control de datos

Entrada:
usuario: juan
password: (vacío)

Resultado esperado:
Status: 400
Respuesta: {"Mensaje": "Faltan datos"}

Estado: OK

Caso: Login inválido (usuario no existe)

Entrada:
usuario: noexiste
password: 123

Resultado esperado:
Status: 401
Respuesta: {'mensaje': 'Datos incorrectos'}

Estado: OK

Caso: Login inválido (password incorrecta)

Entrada:
usuario: edu
password: 999

Resultado esperado:
Status: 401
Respuesta: {'mensaje': 'Datos incorrectos'}

Estado: OK

Caso: Login válido

Entrada:
usuario: edu
password: 123

Resultado esperado:
Status: 200
Respuesta: {'mensaje': 'Login Exitoso'}

Estado: OK