# Sistema Restaurante

## Autor

Gordon Ortega Henri Daniel

---

## Descripción

Sistema de administración para un restaurante desarrollado en Python utilizando Programación Orientada a Objetos (POO), colecciones y persistencia en archivos JSON.

El sistema permite:

- Registrar productos.
- Buscar productos.
- Actualizar productos.
- Eliminar productos.
- Registrar usuarios.
- Consultar usuarios.
- Realizar ventas.
- Consultar ventas por usuario.
- Controlar el stock disponible de los productos.
- Guardar y recuperar la información desde archivos JSON.

---

## Estructura del Proyecto

```
restaurante_app/
│
├── datos/
│   ├── productos.json
│   ├── usuarios.json
│   └── ventas.json
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── usuario.py
│   └── venta.py
│
├── servicios/
│   ├── __init__.py
│   ├── archivo_servicio.py
│   └── restaurante.py
│
├── main.py
└── README.md
```

---

## Componentes del Sistema

### Producto

Representa un producto del restaurante.

Atributos:

- codigo
- nombre
- categoria
- precio
- stock

Validaciones:

- Código obligatorio.
- Nombre obligatorio.
- Precio mayor a cero.
- Stock no negativo.

---

### Usuario

Representa a una persona registrada en el sistema.

Atributos:

- identificacion
- nombre
- correo

---

### Venta

Representa la relación entre un usuario y un producto vendido.

Atributos:

- usuario_id
- producto_codigo
- cantidad

---

### Restaurante

Encargado de administrar:

- Productos
- Usuarios
- Ventas

Operaciones principales:

- Registrar producto.
- Buscar producto.
- Actualizar producto.
- Eliminar producto.
- Registrar usuario.
- Consultar usuarios.
- Vender producto.
- Consultar ventas de un usuario.
- Obtener categorías.

---

### ArchivoServicio

Responsable de la persistencia JSON.

Permite:

- Guardar productos.
- Cargar productos.
- Guardar usuarios.
- Cargar usuarios.
- Guardar ventas.
- Cargar ventas.

---

## Relación Usuario - Producto - Venta

La venta establece una relación entre un usuario registrado y un producto existente.

Flujo:

Usuario
↓
Producto
↓
Validación de cantidad
↓
Validación de stock
↓
Creación de Venta
↓
Registro de Venta
↓
Actualización de stock
↓
Persistencia en JSON

---

## Control de Stock

Cada producto mantiene una cantidad disponible.

Reglas:

- El stock nunca puede ser negativo.
- No se permiten ventas con cantidad menor o igual a cero.
- No se permiten ventas que excedan el stock disponible.
- Al realizar una venta válida el stock disminuye automáticamente.

Ejemplo:

Stock inicial: 10

Venta: 2 unidades

Stock final: 8

---

## Persistencia JSON

El sistema utiliza archivos JSON para almacenar la información.

### productos.json

Guarda:

- codigo
- nombre
- categoria
- precio
- stock

### usuarios.json

Guarda:

- identificacion
- nombre
- correo

### ventas.json

Guarda:

- usuario_id
- producto_codigo
- cantidad

---

## Excepciones Controladas

El sistema controla:

- FileNotFoundError
- JSONDecodeError
- PermissionError
- KeyError
- ValueError

---

## Funcionamiento de la Venta

1. El usuario selecciona la opción vender producto.
2. Se solicita identificación del usuario.
3. Se solicita código del producto.
4. Se solicita cantidad.
5. Se verifica que el usuario exista.
6. Se verifica que el producto exista.
7. Se valida la cantidad.
8. Se valida el stock.
9. Se crea el objeto Venta.
10. Se registra la venta.
11. Se actualiza el stock.
12. Se guardan los cambios en JSON.

---

## Pruebas Realizadas

### Registro de productos

- Producto registrado correctamente.
- Persistencia verificada en productos.json.

### Registro de usuarios

- Usuario registrado correctamente.
- Persistencia verificada en usuarios.json.

### Venta válida

- Venta registrada correctamente.
- Stock actualizado correctamente.
- Persistencia verificada en ventas.json.

### Venta inválida

- Se intentó vender una cantidad mayor al stock disponible.
- El sistema rechazó la operación.

### Recuperación de datos

- Se cerró la aplicación.
- Se ejecutó nuevamente.
- Productos recuperados correctamente.
- Usuarios recuperados correctamente.
- Ventas recuperadas correctamente.

---

## Tecnologías Utilizadas

- Python 3
- Programación Orientada a Objetos
- JSON
- Colecciones (listas, conjuntos, diccionarios y tuplas)

---

## Ejecución

Ejecutar:

```bash
python main.py
```

Luego seleccionar la opción deseada desde el menú principal.