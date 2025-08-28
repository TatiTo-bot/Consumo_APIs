import requests
import time
import curses
from colorama import Fore, Style, init

# Inicializa colorama
init(autoreset=True)

class PlatziStoreAPI:
    def __init__(self):
        self.base_url = "https://api.escuelajs.co/api/v1/"
    
    def mostrar_menu(self):
        """Muestra el menú principal de opciones"""
        print("\n" + "="*50)
        print(f"{Fore.CYAN}        🌟 API PLATZI FAKE STORE - CRUD 🌟{Style.RESET_ALL}")
        print("="*50)
        print(f"{Fore.BLUE}1. 📦 GET - Consultar todos los productos{Style.RESET_ALL}")
        print(f"{Fore.BLUE}2. 🔍 GET - Consultar producto específico{Style.RESET_ALL}")
        print(f"{Fore.BLUE}3. ➕ POST - Crear nuevo producto{Style.RESET_ALL}")
        print(f"{Fore.BLUE}4. ✏️ PUT - Actualizar producto existente{Style.RESET_ALL}")
        print(f"{Fore.BLUE}5. 🗑️ DELETE - Eliminar producto{Style.RESET_ALL}")
        print(f"{Fore.RED}6. 🚪 Salir{Style.RESET_ALL}")
        print("="*50)
    
    def llamar_productos(self):
        """Obtiene todos los productos"""
        try:
            response = requests.get(f"{self.base_url}products/")
            if response.status_code == 200:
                products = response.json()
                print(f"\n{Fore.GREEN}✅ Código de Estado: {response.status_code}{Style.RESET_ALL}")
                print(f"📦 Total de productos encontrados: {len(products)}")
                print("\n--- PRIMEROS 5 PRODUCTOS ---")
                for i, producto in enumerate(products[:5]):
                    print(f"\n{Fore.YELLOW}Producto {i+1}:{Style.RESET_ALL}")
                    print(f"  ID: {producto.get('id')}")
                    print(f"  Título: {producto.get('title')}")
                    print(f"  Precio: ${producto.get('price')}")
                    print(f"  Descripción: {producto.get('description')[:35]}...")
                print(f"\n... y {len(products)-5} productos más")
            else:
                print(f"{Fore.RED}❌ Error: Código de estado {response.status_code}{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}❌ Error al consultar productos: {e}{Style.RESET_ALL}")
    
    def llamar_producto_por_id(self):
        """Obtiene un producto específico por ID"""
        try:
            product_id = input("Ingrese el ID del producto: ")
            response = requests.get(f"{self.base_url}products/{product_id}")
            
            if response.status_code == 200:
                producto = response.json()
                print(f"\n{Fore.GREEN}✅ Código de Estado: {response.status_code}{Style.RESET_ALL}")
                print("\n📦 PRODUCTO ENCONTRADO:")
                print(f"  ID: {producto.get('id')}")
                print(f"  Título: {producto.get('title')}")
                print(f"  Precio: ${producto.get('price')}")
                print(f"  Descripción: {producto.get('description')}")
                print(f"  Categoría ID: {producto.get('category', {}).get('id')}")
                print(f"  Categoría: {producto.get('category', {}).get('name')}")
                print(f"  Imágenes: {len(producto.get('images', []))} imagen(es)")
            else:
                print(f"{Fore.RED}❌ Error: Código de estado {response.status_code}{Style.RESET_ALL}")
                print("Producto no encontrado")
        except Exception as e:
            print(f"{Fore.RED}❌ Error al consultar producto: {e}{Style.RESET_ALL}")
    
    def crear_producto(self):
        """Crea un nuevo producto"""
        try:
            print("\n📝 CREAR NUEVO PRODUCTO")
            title = input("Título del producto: ")
            price = float(input("Precio del producto: $"))
            description = input("Descripción del producto: ")
            category_id = int(input("ID de categoría (1-5): "))
            image_url = input("URL de la imagen (opcional): ")
            
            new_product = {
                "title": title,
                "price": price,
                "description": description,
                "categoryId": category_id,
                "images": [image_url] if image_url else ["https://placeimg.com/640/480/any"]
            }
            
            response = requests.post(f"{self.base_url}products/", json=new_product)
            
            if response.status_code == 201:
                creado_producto = response.json()
                print(f"\n{Fore.GREEN}✅ Código de Estado: {response.status_code}{Style.RESET_ALL}")
                print("🎉 PRODUCTO CREADO EXITOSAMENTE:")
                print(f"  ID: {creado_producto.get('id')}")
                print(f"  Título: {creado_producto.get('title')}")
                print(f"  Precio: ${creado_producto.get('price')}")
                print(f"  Descripción: {creado_producto.get('description')}")
            else:
                print(f"{Fore.RED}❌ Error: Código de estado {response.status_code}{Style.RESET_ALL}")
                print(response.text)
        except ValueError:
            print(f"{Fore.RED}❌ Error: Por favor ingrese valores numéricos válidos{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}❌ Error al crear producto: {e}{Style.RESET_ALL}")
    
    def actualizar_producto(self):
        """Actualiza un producto existente"""
        try:
            product_id = input("Ingrese el ID del producto a actualizar: ")
            
            print(f"\n📝 ACTUALIZAR PRODUCTO ID: {product_id}")
            title = input("Nuevo título del producto: ")
            price = float(input("Nuevo precio del producto: $"))
            description = input("Nueva descripción del producto: ")
            image_url = input("Nueva URL de imagen (opcional): ")
            
            updated_product = {
                "title": title,
                "price": price,
                "description": description,
                "images": [image_url] if image_url else ["https://placeimg.com/640/480/any"]
            }
            
            response = requests.put(f"{self.base_url}products/{product_id}", json=updated_product)
            
            if response.status_code == 200:
                product = response.json()
                print(f"\n{Fore.GREEN}✅ Código de Estado: {response.status_code}{Style.RESET_ALL}")
                print("🔄 PRODUCTO ACTUALIZADO EXITOSAMENTE:")
                print(f"  ID: {product.get('id')}")
                print(f"  Título: {product.get('title')}")
                print(f"  Precio: ${product.get('price')}")
                print(f"  Descripción: {product.get('description')}")
            else:
                print(f"{Fore.RED}❌ Error: Código de estado {response.status_code}{Style.RESET_ALL}")
        except ValueError:
            print(f"{Fore.RED}❌ Error: Por favor ingrese valores numéricos válidos{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}❌ Error al actualizar producto: {e}{Style.RESET_ALL}")
    
    def eliminar_producto(self):
        """Elimina un producto"""
        try:
            product_id = input("Ingrese el ID del producto a eliminar: ")
            
            confirm = input(f"¿Está seguro de eliminar el producto ID {product_id}? (s/n): ")
            if confirm.lower() != 's':
                print(f"{Fore.YELLOW}❌ Operación cancelada{Style.RESET_ALL}")
                return
            
            response = requests.delete(f"{self.base_url}products/{product_id}")
            
            print(f"\n{Fore.GREEN}✅ Código de Estado: {response.status_code}{Style.RESET_ALL}")
            if response.status_code == 200:
                print("🗑️ PRODUCTO ELIMINADO EXITOSAMENTE")
                print("Respuesta:", response.json())
            else:
                print(f"{Fore.RED}❌ Error al eliminar producto{Style.RESET_ALL}")
                
        except Exception as e:
            print(f"{Fore.RED}❌ Error al eliminar producto: {e}{Style.RESET_ALL}")
    
    def gato_despidiendose(self, stdscr):
        """Muestra un gato despidiéndose con animación"""
        cat_frames = [
            r"""
             /\_/\  
            ( o.o ) 
             > ^ <  
            """,
            r"""
             /\_/\  
            ( -.- ) 
             > ^ <  
            """,
            r"""
             /\_/\  
            ( =^.^= )
             > ^ <  ¡Adiós!
            """,
        ]
        for _ in range(5):  # Repite la animación 5 veces
            for frame in cat_frames:
                stdscr.clear()
                stdscr.addstr(0, 0, frame)
                stdscr.refresh()
                time.sleep(0.5)  # Espera medio segundo
    
    def ejecutar(self):
        """Método principal para ejecutar la aplicación"""
        print(f"{Fore.MAGENTA}¡Bienvenido al sistema de gestión de productos! 🎉{Style.RESET_ALL}")
        
        while True:
            self.mostrar_menu()
            
            try:
                opcion = input("\nSelecciona una opción (1-6): ")
                
                if opcion == "1":
                    self.llamar_productos()
                elif opcion == "2":
                    self.llamar_producto_por_id()
                elif opcion == "3":
                    self.crear_producto()
                elif opcion == "4":
                    self.actualizar_producto()
                elif opcion == "5":
                    self.eliminar_producto()
                elif opcion == "6":
                    print(f"\n{Fore.CYAN}👋 ¡Gracias por usar la aplicación! Hasta luego.{Style.RESET_ALL}")
                    curses.wrapper(self.gato_despidiendose)  # Llama a la función de animación
                    break
                else:
                    print(f"{Fore.RED}❌ Opción no válida. Por favor seleccione una opción del 1 al 6.{Style.RESET_ALL}")
                
                input("\nPresione Enter para continuar...")
                
            except KeyboardInterrupt:
                print(f"\n\n{Fore.RED}👋 ¡Hasta luego!{Style.RESET_ALL}")
                break
            except Exception as e:
                print(f"{Fore.RED}❌ Error inesperado: {e}{Style.RESET_ALL}")
                input("\nPresione Enter para continuar...")

if __name__ == "__main__":
    app = PlatziStoreAPI()
    app.ejecutar()