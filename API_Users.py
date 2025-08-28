import requests

base_url = "https://jsonplaceholder.typicode.com"

# Endpoint GET: Consultar Usuarios

"""response_get = requests.get(f"{base_url}/users")
print("GET USERS")
print("Codigo de estado:", response_get.status_code)
print("Respuesta JSON:", response_get.json())"""

# Endpoint POST: Crear Usuario

"""new_user = {
    "name": "Tatiana Torres",
    "username": "TatianaT",
    "email": "tatisalexa@gmail.com",
}

response_post = requests.post(f"{base_url}/users", json=new_user)
print("POST USERS")
print("Codigo de estado:", response_post.status_code)
print("Respuesta JSON:", response_post.json())"""

# Endpoint PUT: Actualizar Usuario

"""updated_user = {
    "name": "Tatiana Torres",
    "username": "TatisT",
    "email": "tatisalexa@gmail.com",
}

response_put = requests.put(f"{base_url}/users/3", json=updated_user)
print("PUT USERS")
print("Codigo de estado:", response_put.status_code)
print("Respuesta JSON:", response_put.json())"""

# Endpoint DELETE: Eliminar Usuario

response_delete = requests.delete(f"{base_url}/users/3")
print("DELETE USERS")
print("Codigo de estado:", response_delete.status_code)
print("Respuesta JSON:", response_delete.json())