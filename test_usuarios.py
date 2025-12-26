import requests

def test_verificar_usuario_uno():
    # 1. Llamamos a la API
    respuesta = requests.get("https://jsonplaceholder.typicode.com/users/1")
    
    # 2. Verificamos que la conexión fue exitosa (Código 200)
    assert respuesta.status_code == 200
    
    # 3. Verificamos que el nombre del usuario sea el correcto
    datos = respuesta.json()
    assert datos["name"] == "Leanne Graham"
    print("\n✅ La API respondió con el nombre correcto")

def test_usuario_no_existe():
    # Buscamos un usuario con ID 9999 que no existe
    respuesta = requests.get("https://jsonplaceholder.typicode.com/users/9999")
    
    # Verificamos que el servidor responda con código 404 (No encontrado)
    assert respuesta.status_code == 404
    print("\n✅ El sistema manejó correctamente un usuario inexistente (404)")