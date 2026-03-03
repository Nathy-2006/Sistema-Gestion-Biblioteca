# ============================================
# Sistema de Gestión de Biblioteca Digital
# Nombre: Nathalia Teresa Barreiro Castro
# Asignatura: Programación Orientado a Objetos POO
# Fecha: 08/03/2026
#
# Descripción:
# Sistema de gestión de biblioteca digital que permite administrar
# libros, usuarios y préstamos utilizando Programación Orientada a
# Objetos y estructuras de datos como listas, tuplas, diccionarios
# y conjuntos.
# ============================================


# -------------------------------
# Clase Libro
# -------------------------------
class Libro:
    def __init__(self, titulo, autor, categoria, isbn):
        self.titulo_autor = (titulo, autor)  # Tupla inmutable
        self.categoria = categoria
        self.isbn = isbn
        self.disponible = True

    def __str__(self):
        return f"Título: {self.titulo_autor[0]}, Autor: {self.titulo_autor[1]}, Categoría: {self.categoria}, ISBN: {self.isbn}, Disponible: {self.disponible}"


# -------------------------------
# Clase Usuario
# -------------------------------
class Usuario:
    def __init__(self, nombre, id_usuario):
        self.nombre = nombre
        self.id_usuario = id_usuario
        self.libros_prestados = []  # Lista

    def prestar_libro(self, libro):
        self.libros_prestados.append(libro)

    def devolver_libro(self, libro):
        if libro in self.libros_prestados:
            self.libros_prestados.remove(libro)

    def listar_libros(self):
        if not self.libros_prestados:
            print("No tiene libros prestados.")
        else:
            for libro in self.libros_prestados:
                print(libro)


# -------------------------------
# Clase Biblioteca
# -------------------------------
class Biblioteca:
    def __init__(self):
        self.libros_disponibles = {}  # Diccionario ISBN -> Libro
        self.usuarios = {}  # Diccionario ID -> Usuario
        self.ids_usuarios = set()  # Conjunto IDs únicos

    # ----- Libros -----
    def añadir_libro(self):
        titulo = input("Título: ")
        autor = input("Autor: ")
        categoria = input("Categoría: ")
        isbn = input("ISBN: ")

        if isbn in self.libros_disponibles:
            print("El libro ya existe.")
        else:
            libro = Libro(titulo, autor, categoria, isbn)
            self.libros_disponibles[isbn] = libro
            print("Libro añadido correctamente.")

    def quitar_libro(self):
        isbn = input("Ingrese ISBN del libro a eliminar: ")
        if isbn in self.libros_disponibles:
            del self.libros_disponibles[isbn]
            print("Libro eliminado.")
        else:
            print("Libro no encontrado.")

    # ----- Usuarios -----
    def registrar_usuario(self):
        nombre = input("Nombre del usuario: ")
        id_usuario = input("ID del usuario: ")

        if id_usuario in self.ids_usuarios:
            print("ID ya registrado.")
        else:
            usuario = Usuario(nombre, id_usuario)
            self.usuarios[id_usuario] = usuario
            self.ids_usuarios.add(id_usuario)
            print("Usuario registrado correctamente.")

    def dar_baja_usuario(self):
        id_usuario = input("ID del usuario a eliminar: ")
        if id_usuario in self.ids_usuarios:
            del self.usuarios[id_usuario]
            self.ids_usuarios.remove(id_usuario)
            print("Usuario eliminado.")
        else:
            print("Usuario no encontrado.")

    # ----- Préstamos -----
    def prestar_libro(self):
        isbn = input("ISBN del libro: ")
        id_usuario = input("ID del usuario: ")

        if isbn not in self.libros_disponibles:
            print("Libro no encontrado.")
            return

        if id_usuario not in self.ids_usuarios:
            print("Usuario no registrado.")
            return

        libro = self.libros_disponibles[isbn]
        usuario = self.usuarios[id_usuario]

        if libro.disponible:
            libro.disponible = False
            usuario.prestar_libro(libro)
            print("Libro prestado correctamente.")
        else:
            print("Libro no disponible.")

    def devolver_libro(self):
        isbn = input("ISBN del libro: ")
        id_usuario = input("ID del usuario: ")

        if isbn in self.libros_disponibles and id_usuario in self.ids_usuarios:
            libro = self.libros_disponibles[isbn]
            usuario = self.usuarios[id_usuario]

            if libro in usuario.libros_prestados:
                libro.disponible = True
                usuario.devolver_libro(libro)
                print("Libro devuelto correctamente.")
            else:
                print("Ese usuario no tiene ese libro.")
        else:
            print("Datos incorrectos.")

    # ----- Búsqueda -----
    def buscar_libro(self):
        opcion = input("Buscar por: 1.Título 2.Autor 3.Categoría: ")

        if opcion == "1":
            titulo = input("Ingrese título: ")
            for libro in self.libros_disponibles.values():
                if libro.titulo_autor[0].lower() == titulo.lower():
                    print(libro)

        elif opcion == "2":
            autor = input("Ingrese autor: ")
            for libro in self.libros_disponibles.values():
                if libro.titulo_autor[1].lower() == autor.lower():
                    print(libro)

        elif opcion == "3":
            categoria = input("Ingrese categoría: ")
            for libro in self.libros_disponibles.values():
                if libro.categoria.lower() == categoria.lower():
                    print(libro)
        else:
            print("Opción inválida.")

    def listar_libros_usuario(self):
        id_usuario = input("ID del usuario: ")
        if id_usuario in self.ids_usuarios:
            self.usuarios[id_usuario].listar_libros()
        else:
            print("Usuario no encontrado.")


# -------------------------------
# MENÚ INTERACTIVO
# -------------------------------
def menu():
    biblioteca = Biblioteca()

    while True:
        print("\n===== BIBLIOTECA DIGITAL =====")
        print("1. Añadir libro")
        print("2. Quitar libro")
        print("3. Registrar usuario")
        print("4. Dar de baja usuario")
        print("5. Prestar libro")
        print("6. Devolver libro")
        print("7. Buscar libro")
        print("8. Listar libros de un usuario")
        print("9. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            biblioteca.añadir_libro()
        elif opcion == "2":
            biblioteca.quitar_libro()
        elif opcion == "3":
            biblioteca.registrar_usuario()
        elif opcion == "4":
            biblioteca.dar_baja_usuario()
        elif opcion == "5":
            biblioteca.prestar_libro()
        elif opcion == "6":
            biblioteca.devolver_libro()
        elif opcion == "7":
            biblioteca.buscar_libro()
        elif opcion == "8":
            biblioteca.listar_libros_usuario()
        elif opcion == "9":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción inválida.")


# Ejecutar menú
menu()