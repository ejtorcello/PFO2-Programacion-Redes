import requests  # ✅ ESTO es lo correcto

BASE_URL = "http://127.0.0.1:5000"

HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json"
}


def registro():
    usuario = input("Nuevo usuario: ")
    password = input("Contraseña: ")

    r = requests.post(   # ✅ requests, no request
        f"{BASE_URL}/registro",
        json={"usuario": usuario, "contrasenia": password},
        headers=HEADERS
    )

    print("Status:", r.status_code)
    print("Respuesta:", r.json())


def login():
    usuario = input("Usuario: ")
    password = input("Contraseña: ")

    r = requests.post(   # ✅ correcto
        f"{BASE_URL}/login",
        json={"usuario": usuario, "contrasenia": password},
        headers=HEADERS
    )

    print("Status:", r.status_code)
    print("Respuesta:", r.json())


def menu():
    while True:
        print("\n--- MENU ---")
        print("1. Registrarse")
        print("2. Login")
        print("3. Salir")

        op = input("Opción: ")

        if op == "1":
            registro()
        elif op == "2":
            login()
        elif op == "3":
            break
        else:
            print("Opción inválida")


if __name__ == "__main__":
    menu()