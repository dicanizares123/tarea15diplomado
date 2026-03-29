# Reto 3 - Optimizacion con estructuras de datos avanzadas

## Problema que resuelve

En un sistema basico de inventario y pedidos, manejar productos y pedidos solo con listas simples puede volver ineficiente la logica cuando se requiere:

- Gestion dinamica del inventario (altas, bajas y busquedas).
- Procesar pedidos en orden exacto de llegada.
- Recuperar cambios ante errores operativos (deshacer).

Este proyecto optimiza esas necesidades aplicando estructuras avanzadas.

## Estructuras de datos implementadas y justificacion

### 1) Lista enlazada (Inventario)

Se usa para almacenar productos de forma dinamica.

**Justificacion:**

- Permite insertar y eliminar nodos sin reorganizar toda la estructura.
- Es adecuada para colecciones que cambian constantemente (inventario).

Implementacion principal en la clase `InventarioListaEnlazada`.

### 2) Cola FIFO (Pedidos pendientes)

Se usa para registrar pedidos y procesarlos en orden de llegada.

**Justificacion:**

- Mantiene la regla de negocio "primero en entrar, primero en salir".
- Evita que pedidos recientes se atiendan antes que pedidos antiguos.

Implementacion principal en la clase `ColaPedidos`.

### 3) Pila (Historial de acciones)

Se usa para guardar acciones de inventario y permitir deshacer la ultima operacion.

**Justificacion:**

- Sigue logica LIFO, ideal para "undo".
- Facilita recuperacion rapida ante cambios incorrectos.

Implementacion principal en la clase `PilaAcciones`.

## Funcionalidades implementadas

- Registro de productos en inventario.
- Eliminacion de productos.
- Actualizacion de stock.
- Registro de pedidos pendientes.
- Procesamiento de pedidos en orden FIFO.
- Deshacer ultima accion de inventario (alta, baja o cambio de stock).
- Demostracion automatica de flujo completo.

## Requisitos

- Python 3.10 o superior.

## Instrucciones de ejecucion

1. Abrir terminal en la carpeta del proyecto.
2. Ejecutar:

```bash
python problema1.py
```

## Ejemplo de ejecucion (resumen)

Al ejecutar el script, se muestra una demostracion con:

1. Alta de productos en inventario.
2. Registro de pedidos en cola FIFO.
3. Procesamiento de pedidos (incluye un caso con stock insuficiente).
4. Cambio de stock y deshacer usando pila.

Salida esperada (fragmento):

```text
=== DEMO RETO 3: INVENTARIO + PEDIDOS ===
...
- Pedido PED-01 procesado: 2 unidad(es) de Teclado.
- Pedido PED-02 procesado: 1 unidad(es) de Monitor.
- Pedido PED-03 en espera: stock insuficiente de Teclado.
...
Despues de deshacer ultima accion:
...
```

## Archivos de la entrega

- `problema1.py`: codigo fuente con la implementacion del reto.
- `README.md`: documentacion del problema, estructuras de datos e instrucciones de uso.

## Evidencia visual

![alt text](image-1.png)
