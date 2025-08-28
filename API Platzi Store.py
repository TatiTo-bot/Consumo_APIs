import requests

base_url = "https://api.escuelajs.co/api/v1/"

# Endpoint GET: Consultar Productos

response_get = requests.get(f"{base_url}products/")
datos = response_get.json()
print("GET PRODUCTS")
print("Codigo de Estado:", response_get.status_code)
print("Productos:", datos)


# Endpoint POST: Crear Producto

new_product = {
    "title": "Jeans entubados",
    "price": 50,
    "description": "Jeans entubados para damas",
    "categoryId": 1,
    "images": [
        "https://basicjeans.co/cdn/shop/products/4_5_6eacef5d-30c5-48a0-b275-778de7838d9a.jpg?v=1751130904&width=1946"
    ]
}
response_post = requests.post(f"{base_url}products/", json=new_product)
datos_post = response_post.json()
print("POST Crear Producto")
print("Codigo de Estado:", response_post.status_code)
print("Producto Creado:", datos_post)



# Endpoint PUT: Actualizar Producto
product_updated = {
    "title": "Jeans slimfit",
    "price": 20,
    "description": "Jeans entubados para damas",
    "images": [
        "https://placeimg.com/640/480/any"
    ]
}
response_put = requests.put(f"{base_url}products/90", json=product_updated)
datos_put = response_put.json()
print("\n PUT PRODUCT")
print("Codigo de Estado:", response_put.status_code)
print("Producto Actualizado:", datos_put)


# Endpoint DELETE: Eliminar un Producto
response_delete = requests.delete(f"{base_url}products/90")
print("\nDELETE /products/90")
print("Código de Estado:", response_delete.status_code)
print("Respuesta JSON:", response_delete.json())