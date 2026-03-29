from dataclasses import dataclass
from typing import Optional, List


@dataclass
class Producto:
	"""Representa un producto del inventario."""

	codigo: str
	nombre: str
	cantidad: int
	precio: float


class NodoProducto:
	"""Nodo para la lista enlazada de productos."""

	def __init__(self, producto: Producto):
		self.producto = producto
		self.siguiente: Optional["NodoProducto"] = None


class InventarioListaEnlazada:
	"""Inventario dinamico implementado con una lista enlazada simple."""

	def __init__(self):
		self.cabeza: Optional[NodoProducto] = None

	def agregar_producto(self, producto: Producto) -> bool:
		if self.buscar_producto(producto.codigo) is not None:
			return False

		nuevo = NodoProducto(producto)
		if self.cabeza is None:
			self.cabeza = nuevo
			return True

		actual = self.cabeza
		while actual.siguiente is not None:
			actual = actual.siguiente
		actual.siguiente = nuevo
		return True

	def buscar_producto(self, codigo: str) -> Optional[Producto]:
		actual = self.cabeza
		while actual is not None:
			if actual.producto.codigo == codigo:
				return actual.producto
			actual = actual.siguiente
		return None

	def eliminar_producto(self, codigo: str) -> Optional[Producto]:
		actual = self.cabeza
		anterior = None

		while actual is not None:
			if actual.producto.codigo == codigo:
				if anterior is None:
					self.cabeza = actual.siguiente
				else:
					anterior.siguiente = actual.siguiente
				return actual.producto
			anterior = actual
			actual = actual.siguiente
		return None

	def actualizar_cantidad(self, codigo: str, nueva_cantidad: int) -> bool:
		producto = self.buscar_producto(codigo)
		if producto is None:
			return False
		producto.cantidad = nueva_cantidad
		return True

	def listar_productos(self) -> List[Producto]:
		productos = []
		actual = self.cabeza
		while actual is not None:
			productos.append(actual.producto)
			actual = actual.siguiente
		return productos


class PilaAcciones:
	"""Pila para guardar historial de acciones y permitir deshacer."""

	def __init__(self):
		self._datos = []

	def push(self, accion: dict) -> None:
		self._datos.append(accion)

	def pop(self) -> Optional[dict]:
		if not self._datos:
			return None
		return self._datos.pop()

	def esta_vacia(self) -> bool:
		return len(self._datos) == 0


@dataclass
class Pedido:
	"""Representa un pedido realizado por un cliente."""

	id_pedido: str
	codigo_producto: str
	cantidad: int


class ColaPedidos:
	"""Cola FIFO para procesar pedidos en orden de llegada."""

	def __init__(self):
		self._datos = []

	def encolar(self, pedido: Pedido) -> None:
		self._datos.append(pedido)

	def desencolar(self) -> Optional[Pedido]:
		if not self._datos:
			return None
		return self._datos.pop(0)

	def esta_vacia(self) -> bool:
		return len(self._datos) == 0

	def listar(self) -> List[Pedido]:
		return list(self._datos)


class SistemaInventarioPedidos:
	"""Coordina inventario, pedidos pendientes y deshacer operaciones."""

	def __init__(self):
		self.inventario = InventarioListaEnlazada()
		self.historial = PilaAcciones()
		self.pedidos_pendientes = ColaPedidos()

	def registrar_producto(self, codigo: str, nombre: str, cantidad: int, precio: float) -> bool:
		producto = Producto(codigo, nombre, cantidad, precio)
		agregado = self.inventario.agregar_producto(producto)
		if agregado:
			self.historial.push(
				{
					"tipo": "alta",
					"producto": Producto(codigo, nombre, cantidad, precio),
				}
			)
		return agregado

	def eliminar_producto(self, codigo: str) -> bool:
		eliminado = self.inventario.eliminar_producto(codigo)
		if eliminado is None:
			return False

		self.historial.push(
			{
				"tipo": "baja",
				"producto": Producto(
					eliminado.codigo,
					eliminado.nombre,
					eliminado.cantidad,
					eliminado.precio,
				),
			}
		)
		return True

	def cambiar_stock(self, codigo: str, nueva_cantidad: int) -> bool:
		producto = self.inventario.buscar_producto(codigo)
		if producto is None:
			return False

		cantidad_anterior = producto.cantidad
		actualizado = self.inventario.actualizar_cantidad(codigo, nueva_cantidad)
		if actualizado:
			self.historial.push(
				{
					"tipo": "stock",
					"codigo": codigo,
					"cantidad_anterior": cantidad_anterior,
				}
			)
		return actualizado

	def deshacer_ultima_accion(self) -> bool:
		accion = self.historial.pop()
		if accion is None:
			return False

		if accion["tipo"] == "alta":
			self.inventario.eliminar_producto(accion["producto"].codigo)
			return True

		if accion["tipo"] == "baja":
			self.inventario.agregar_producto(accion["producto"])
			return True

		if accion["tipo"] == "stock":
			self.inventario.actualizar_cantidad(
				accion["codigo"],
				accion["cantidad_anterior"],
			)
			return True

		return False

	def registrar_pedido(self, id_pedido: str, codigo_producto: str, cantidad: int) -> bool:
		if self.inventario.buscar_producto(codigo_producto) is None:
			return False

		self.pedidos_pendientes.encolar(Pedido(id_pedido, codigo_producto, cantidad))
		return True

	def procesar_siguiente_pedido(self) -> Optional[str]:
		pedido = self.pedidos_pendientes.desencolar()
		if pedido is None:
			return None

		producto = self.inventario.buscar_producto(pedido.codigo_producto)
		if producto is None:
			return (
				f"Pedido {pedido.id_pedido} no procesado: producto {pedido.codigo_producto} "
				"no existe."
			)

		if producto.cantidad < pedido.cantidad:
			return (
				f"Pedido {pedido.id_pedido} en espera: stock insuficiente de "
				f"{producto.nombre}."
			)

		producto.cantidad -= pedido.cantidad
		return (
			f"Pedido {pedido.id_pedido} procesado: {pedido.cantidad} unidad(es) de "
			f"{producto.nombre}."
		)


def mostrar_inventario(sistema: SistemaInventarioPedidos) -> None:
	productos = sistema.inventario.listar_productos()
	print("\nINVENTARIO ACTUAL")
	if not productos:
		print("- Sin productos registrados")
		return

	for p in productos:
		print(f"- {p.codigo} | {p.nombre} | stock={p.cantidad} | precio=${p.precio:.2f}")


def mostrar_pedidos(sistema: SistemaInventarioPedidos) -> None:
	pedidos = sistema.pedidos_pendientes.listar()
	print("\nPEDIDOS PENDIENTES (FIFO)")
	if not pedidos:
		print("- Sin pedidos pendientes")
		return

	for ped in pedidos:
		print(f"- {ped.id_pedido} | producto={ped.codigo_producto} | cantidad={ped.cantidad}")


def ejecutar_demostracion() -> None:
	print("=== DEMO RETO 3: INVENTARIO + PEDIDOS ===")
	sistema = SistemaInventarioPedidos()

	print("\n1) Alta de productos en lista enlazada")
	sistema.registrar_producto("P001", "Teclado", 20, 25.50)
	sistema.registrar_producto("P002", "Mouse", 30, 12.00)
	sistema.registrar_producto("P003", "Monitor", 10, 199.99)
	mostrar_inventario(sistema)

	print("\n2) Registro de pedidos en cola FIFO")
	sistema.registrar_pedido("PED-01", "P001", 2)
	sistema.registrar_pedido("PED-02", "P003", 1)
	sistema.registrar_pedido("PED-03", "P001", 25)
	mostrar_pedidos(sistema)

	print("\n3) Procesamiento de pedidos")
	while not sistema.pedidos_pendientes.esta_vacia():
		resultado = sistema.procesar_siguiente_pedido()
		print(f"- {resultado}")
	mostrar_inventario(sistema)

	print("\n4) Cambio de stock y deshacer con pila")
	sistema.cambiar_stock("P002", 5)
	mostrar_inventario(sistema)
	sistema.deshacer_ultima_accion()
	print("\nDespues de deshacer ultima accion:")
	mostrar_inventario(sistema)


if __name__ == "__main__":
	ejecutar_demostracion()
