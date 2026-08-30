from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.restaurante import Restaurante
from servicios.archivo_servicio import ArchivoServicio


def registrar_producto(restaurante, archivo_servicio):
    try:
        codigo = input("Código: ")
        nombre = input("Nombre: ")
        categoria = input("Categoría: ")
        precio = float(input("Precio: "))
        stock = int(input("Stock: "))

        producto = Producto(
            codigo,
            nombre,
            categoria,
            precio,
            stock
        )

        if restaurante.registrar_producto(producto):
            archivo_servicio.guardar_productos(
                restaurante.listar_productos()
            )
            print("Producto registrado correctamente.")
        else:
            print("Ya existe un producto con ese código.")

    except ValueError as e:
        print(e)


def buscar_producto(restaurante):
    codigo = input("Ingrese código: ")

    producto = restaurante.buscar_producto(codigo)

    if producto:
        print(producto)
    else:
        print("Producto no encontrado.")


def actualizar_producto(restaurante, archivo_servicio):
    codigo = input("Código del producto: ")

    if restaurante.buscar_producto(codigo):

        nombre = input("Nuevo nombre: ")
        categoria = input("Nueva categoría: ")

        try:
            precio = float(input("Nuevo precio: "))
            stock = int(input("Nuevo stock: "))
        except ValueError:
            print("Datos inválidos.")
            return

        producto = restaurante.buscar_producto(codigo)

        producto.nombre = nombre
        producto.categoria = categoria
        producto.precio = precio
        producto.stock = stock

        archivo_servicio.guardar_productos(
            restaurante.listar_productos()
        )

        print("Producto actualizado.")

    else:
        print("Producto no encontrado.")


def eliminar_producto(restaurante, archivo_servicio):
    codigo = input("Código del producto: ")

    if restaurante.eliminar_producto(codigo):

        archivo_servicio.guardar_productos(
            restaurante.listar_productos()
        )

        print("Producto eliminado.")
    else:
        print("Producto no encontrado.")


def listar_productos(restaurante):

    productos = restaurante.listar_productos()

    if not productos:
        print("No existen productos.")
        return

    for producto in productos:
        print(producto)


def registrar_usuario(restaurante, archivo_servicio):

    identificacion = input("Identificación: ")
    nombre = input("Nombre: ")
    correo = input("Correo: ")

    usuario = Usuario(
        identificacion,
        nombre,
        correo
    )

    if restaurante.registrar_usuario(usuario):

        archivo_servicio.guardar_usuarios(
            restaurante.usuarios
        )

        print("Usuario registrado.")

    else:
        print(
            "Ya existe un usuario con esa identificación."
        )


def listar_usuarios(restaurante):

    usuarios = restaurante.listar_usuarios()

    if not usuarios:
        print("No existen usuarios.")
        return

    for usuario in usuarios:
        print(usuario)


def vender_producto(
    restaurante,
    archivo_servicio
):

    try:

        usuario = input(
            "Identificación usuario: "
        )

        codigo = input(
            "Código producto: "
        )

        cantidad = int(
            input("Cantidad: ")
        )

        if restaurante.vender_producto(
            codigo,
            usuario,
            cantidad
        ):

            archivo_servicio.guardar_productos(
                restaurante.productos
            )

            archivo_servicio.guardar_ventas(
                restaurante.ventas
            )

            print(
                "Venta realizada correctamente."
            )

        else:

            print(
                "No fue posible realizar la venta."
            )

    except ValueError:
        print("Cantidad inválida.")


def consultar_ventas_usuario(restaurante):

    identificacion = input(
        "Identificación del usuario: "
    )

    ventas = restaurante.consultar_ventas_usuario(
        identificacion
    )

    if not ventas:

        print("No existen ventas.")

    else:

        print("\nVENTAS DEL USUARIO")

        for venta in ventas:
            print(venta)


def mostrar_categorias(restaurante):

    categorias = restaurante.obtener_categorias()

    if categorias:

        print("Categorías registradas:")

        for categoria in categorias:
            print("-", categoria)

    else:

        print(
            "No existen categorías registradas."
        )


def main():

    restaurante = Restaurante()

    archivo_servicio = ArchivoServicio(
        "datos/productos.json"
    )

    productos = archivo_servicio.cargar_productos()
    usuarios = archivo_servicio.cargar_usuarios()
    ventas = archivo_servicio.cargar_ventas()

    restaurante.productos = productos
    restaurante.usuarios = usuarios
    restaurante.ventas = ventas

    while True:

        print("\n================================")
        print(" SISTEMA DE RESTAURANTE ")
        print("================================")

        print("1. Registrar producto")
        print("2. Buscar producto")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("5. Listar productos")
        print("6. Registrar usuario")
        print("7. Listar usuarios")
        print("8. Mostrar categorías")
        print("9. Vender producto")
        print("10. Consultar ventas usuario")
        print("11. Salir")

        try:

            opcion = int(
                input("Seleccione una opción: ")
            )

        except ValueError:

            print(
                "Ingrese un número válido."
            )

            continue

        if opcion == 1:

            registrar_producto(
                restaurante,
                archivo_servicio
            )

        elif opcion == 2:

            buscar_producto(restaurante)

        elif opcion == 3:

            actualizar_producto(
                restaurante,
                archivo_servicio
            )

        elif opcion == 4:

            eliminar_producto(
                restaurante,
                archivo_servicio
            )

        elif opcion == 5:

            listar_productos(restaurante)

        elif opcion == 6:

            registrar_usuario(
                restaurante,
                archivo_servicio
            )

        elif opcion == 7:

            listar_usuarios(restaurante)

        elif opcion == 8:

            mostrar_categorias(restaurante)

        elif opcion == 9:

            vender_producto(
                restaurante,
                archivo_servicio
            )

        elif opcion == 10:

            consultar_ventas_usuario(
                restaurante
            )

        elif opcion == 11:

            print("Programa finalizado.")
            break

        else:

            print("Opción inválida.")


if __name__ == "__main__":
    main()