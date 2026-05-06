import sqlite3
from flask import Flask, flash, get_flashed_messages, redirect, request, jsonify, render_template_string
from werkzeug.security import generate_password_hash, check_password_hash


app = Flask(__name__)
#creacion de la base de datos
DB_NAME= "gestion_tareas.db"

def init_db():
    conn=sqlite3.connect(DB_NAME)   
    cursor=conn.cursor()

    #tabla de usuarios
    cursor.execute('''
                    CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL
        )                                                                                                                               
    ''')
    conn.commit()
    conn.close()

    
    #Registrar usuarios
@app.route('/registro', methods=['POST'])
def registro():
    web=True
    if request.is_json:
        web=False
        datos = request.get_json()
        usuario = datos.get('usuario')
        password = datos.get('contrasenia')
    else:
     usuario = request.form.get('usuario')
     password = request.form.get('contrasenia')
    if not usuario or not password:
        if web==False:
            return jsonify({'error': 'Faltan datos'}), 400
       
        return """<script>
    alert("Datos incorrectos");
    window.location.href = "/admin";
</script>
"""

    password_hash = generate_password_hash(password)

    

    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute('INSERT INTO usuarios (usuario, password_hash) VALUES (?, ?)', (usuario, password_hash))
        conn.commit()
        if web==False:
            return jsonify({'mensaje': 'Usuario registrado con éxito'}), 201
        return  """<script>
    alert("El usuario se registró con éxito");
    window.location.href = "/admin";
</script>
"""
    except sqlite3.IntegrityError:
        if web==False:
            return jsonify({'error': 'El usuario ya existe'}), 409
        return  """<script>
    alert("El usuario ya existe");
    window.location.href = "/admin";
</script>
"""
    finally:
        conn.close()
 #Inicio de sesion 
@app.route('/login', methods=['POST'])
def login():
    web=False
    if request.is_json:
       
       datos = request.get_json()
       print("hola", flush=True)
       print(datos, flush=True)
       usuario = datos.get('usuario')
       password = datos.get('contrasenia')
       if not usuario or not password:
        return jsonify({'error': 'Faltan datos'}), 400
    else:
      web=True  
      usuario = request.form.get('usuario')
      password = request.form.get('contrasenia')
      print(usuario, password)
    

    

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('SELECT password_hash FROM usuarios WHERE usuario = ?', (usuario,))
    resultado = cursor.fetchone()
    conn.close()

    if resultado and check_password_hash(resultado[0], password):
        if web==False: 
            return jsonify({'mensaje': 'Login Exitoso'}), 200
        else:
            return redirect('/tareas')
    if web==False:
         return jsonify({'mensaje': 'Datos incorrectos'}), 401
    else:
         
        return """<script>
    alert("Usuario o contraseña incorrectos");
    window.location.href = "/";
</script>
"""
#gestion de tareas (vista de inicio)
@app.route('/tareas', methods=['GET'])
def tareas():
    html_content ="""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Gestión de Tareas</title>
    <h1>Gestión de Tareas</h1>
    <p>Bienvenido </p>
    <p2>Tareas pendientes: </p2>
    """
    return render_template_string(html_content)
@app.route('/')
def cliente():

     #usuario = input("Ingrese su nombre de usuario: ")
        #contrasenia = input("Ingrese su contraseña: ")
    html_content="""<!-- login.html -->
    <form action="http://localhost:5000/login" method="POST">
    <h1>Iniciar Sesión</h1>
    
    <label>Usuario:</label>
    <input type="text" name="usuario" required>
    
    <label>Contraseña:</label>
    <input type="password" name="contrasenia" required>
    
    <button type="submit">Iniciar Sesión</button>
    </form>"""
    
    # data = {
       #     'usuario': usuario,
     #       'contrasenia': contrasenia
        #}

       # response = request.post(url, json=data)
      #  print(response.json())"""
    return render_template_string(html_content)

@app.route('/admin')
def admin():
    listado_usuarios = obtener_usuarios()

    html_content = """
    <h1>Panel de Administración</h1>

    <form action="/registro" method="POST">
        <input type="text" name="usuario" placeholder="Usuario" required>
        <input type="password" name="contrasenia" placeholder="Contraseña" required>
        <button type="submit">Agregar Usuario</button>
    </form>

    <h2>Usuarios creados:</h2>
    <ul>
    {% for u in listado_usuarios %}
        <li>
            ID: {{ u[0] }} |
            Usuario: {{ u[1] }} |
            Hash: {{ u[2] }}
        </li>
    {% endfor %}
    </ul>
    """

    return render_template_string(html_content, listado_usuarios=listado_usuarios)

def obtener_usuarios():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT id, usuario, password_hash FROM usuarios")
    filas = cursor.fetchall()

    conn.close()
    return filas

if __name__ == '__main__':
    init_db()
    #
    # cliente()
    app.run(debug=True, port=5000)
