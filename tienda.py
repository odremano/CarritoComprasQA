"""
Sistema de Tienda con Carrito de Compras
Trabajo Práctico - Testing de Software
Desarrollado con Programación Orientada a Objetos en Python
"""


class Producto:
    """Representa un producto disponible en la tienda."""

    def __init__(self, id_producto: int, nombre: str, precio: float, stock: int):
        if precio < 0:
            raise ValueError("El precio no puede ser negativo.")
        if stock < 0:
            raise ValueError("El stock no puede ser negativo.")
        self.id_producto = id_producto
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def hay_stock(self, cantidad: int) -> bool:
        return self.stock >= cantidad

    def reducir_stock(self, cantidad: int):
        if not self.hay_stock(cantidad):
            raise ValueError(f"Stock insuficiente para '{self.nombre}'.")
        self.stock -= cantidad

    def reponer_stock(self, cantidad: int):
        if cantidad <= 0:
            raise ValueError("La cantidad a reponer debe ser positiva.")
        self.stock += cantidad

    def __str__(self):
        return f"[{self.id_producto}] {self.nombre} - ${self.precio:.2f} (Stock: {self.stock})"


class ItemCarrito:
    """Representa un producto dentro del carrito con su cantidad."""

    def __init__(self, producto: Producto, cantidad: int):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a cero.")
        self.producto = producto
        self.cantidad = cantidad

    @property
    def subtotal(self) -> float:
        return self.producto.precio * self.cantidad

    def __str__(self):
        return f"{self.producto.nombre} x{self.cantidad} = ${self.subtotal:.2f}"


class Carrito:
    """Gestiona los items seleccionados por el cliente."""

    def __init__(self):
        self._items: list[ItemCarrito] = []

    def agregar_producto(self, producto: Producto, cantidad: int):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a cero.")
        if not producto.hay_stock(cantidad):
            raise ValueError(f"Stock insuficiente para '{producto.nombre}'.")

        for item in self._items:
            if item.producto.id_producto == producto.id_producto:
                nueva_cantidad = item.cantidad + cantidad
                if not producto.hay_stock(nueva_cantidad):
                    raise ValueError(f"Stock insuficiente para '{producto.nombre}'.")
                item.cantidad = nueva_cantidad
                return

        self._items.append(ItemCarrito(producto, cantidad))

    def eliminar_producto(self, id_producto: int):
        for item in self._items:
            if item.producto.id_producto == id_producto:
                self._items.remove(item)
                return
        raise ValueError(f"Producto con ID {id_producto} no encontrado en el carrito.")

    def vaciar(self):
        self._items.clear()

    @property
    def total(self) -> float:
        return sum(item.subtotal for item in self._items)

    @property
    def cantidad_items(self) -> int:
        return len(self._items)

    @property
    def items(self) -> list[ItemCarrito]:
        return list(self._items)

    def __str__(self):
        if not self._items:
            return "El carrito está vacío."
        lineas = [str(item) for item in self._items]
        lineas.append(f"Total: ${self.total:.2f}")
        return "\n".join(lineas)


class Pedido:
    """Representa una orden de compra generada a partir de un carrito."""

    _contador = 1

    def __init__(self, carrito: Carrito, cliente: str):
        if not carrito.items:
            raise ValueError("No se puede crear un pedido con el carrito vacío.")
        self.id_pedido = Pedido._contador
        Pedido._contador += 1
        self.cliente = cliente
        self.items = carrito.items
        self.total = carrito.total
        self.estado = "pendiente"  # pendiente | confirmado | cancelado

    def confirmar(self):
        if self.estado != "pendiente":
            raise ValueError(f"No se puede confirmar un pedido en estado '{self.estado}'.")
        # Descontar stock de cada producto
        for item in self.items:
            item.producto.reducir_stock(item.cantidad)
        self.estado = "confirmado"

    def cancelar(self):
        if self.estado == "cancelado":
            raise ValueError("El pedido ya está cancelado.")
        if self.estado == "confirmado":
            # Devolver stock
            for item in self.items:
                item.producto.reponer_stock(item.cantidad)
        self.estado = "cancelado"

    def __str__(self):
        lineas = [
            f"=== Pedido #{self.id_pedido} ===",
            f"Cliente: {self.cliente}",
            f"Estado: {self.estado}",
        ]
        for item in self.items:
            lineas.append(f"  {item}")
        lineas.append(f"Total: ${self.total:.2f}")
        return "\n".join(lineas)


class Tienda:
    """Gestiona el catálogo de productos y los pedidos realizados."""

    def __init__(self, nombre: str):
        self.nombre = nombre
        self._catalogo: dict[int, Producto] = {}
        self._pedidos: list[Pedido] = []

    def agregar_producto(self, producto: Producto):
        if producto.id_producto in self._catalogo:
            raise ValueError(f"Ya existe un producto con ID {producto.id_producto}.")
        self._catalogo[producto.id_producto] = producto

    def buscar_producto(self, id_producto: int) -> Producto:
        if id_producto not in self._catalogo:
            raise ValueError(f"Producto con ID {id_producto} no encontrado.")
        return self._catalogo[id_producto]

    def registrar_pedido(self, pedido: Pedido):
        self._pedidos.append(pedido)

    def listar_catalogo(self):
        if not self._catalogo:
            print("El catálogo está vacío.")
            return
        print(f"\n=== Catálogo de {self.nombre} ===")
        for producto in self._catalogo.values():
            print(producto)

    def listar_pedidos(self):
        if not self._pedidos:
            print("No hay pedidos registrados.")
            return
        for pedido in self._pedidos:
            print(pedido)


# ─── Ejemplo de uso ───────────────────────────────────────────────────────────

if __name__ == "__main__":
    # Crear tienda
    tienda = Tienda("TechStore")

    # Cargar catálogo
    tienda.agregar_producto(Producto(1, "Teclado Mecánico", 45000.0, 10))
    tienda.agregar_producto(Producto(2, "Mouse Inalámbrico", 18000.0, 5))
    tienda.agregar_producto(Producto(3, "Monitor 24\"", 120000.0, 3))

    tienda.listar_catalogo()

    # Cliente hace una compra
    carrito = Carrito()
    carrito.agregar_producto(tienda.buscar_producto(1), 2)  # 2 teclados
    carrito.agregar_producto(tienda.buscar_producto(2), 1)  # 1 mouse

    print("\n=== Carrito ===")
    print(carrito)

    # Generar y confirmar pedido
    pedido = Pedido(carrito, "Jesús García")
    pedido.confirmar()
    tienda.registrar_pedido(pedido)

    print("\n")
    print(pedido)

    # Ver stock actualizado
    tienda.listar_catalogo()