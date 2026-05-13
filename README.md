# TechStore — Trabajo Práctico Final (QAUB)

Tienda online de ejemplo (**TechStore**) con catálogo, carrito, generación de pedidos y cambio de estado (confirmar / cancelar). La capa de negocio está en Python orientado a objetos (`tienda.py`); la interfaz web y la API están en Flask (`app.py`).

## Contenido del repositorio

| Archivo / carpeta | Rol |
|-------------------|-----|
| `tienda.py` | Modelos: `Producto`, `ItemCarrito`, `Carrito`, `Pedido`, `Tienda` |
| `app.py` | Aplicación Flask: rutas web, serialización JSON y arranque del servidor |
| `templates/index.html` | Frontend (catálogo, carrito y pedidos) consumiendo la API |

## Requisitos

- **Python** 3.10 o superior (el proyecto usa anotaciones de tipos compatibles con 3.10+).

## Entorno virtual e instalación

```bash
cd "/ruta/al/proyecto"
python3 -m venv .venv
source .venv/bin/activate   # Linux / macOS
# .venv\Scripts\activate    # Windows
pip install Flask
```

## Cómo ejecutar la aplicación

```bash
python app.py
```

Por defecto el servidor arranca en modo depuración en el **puerto 5000**. Abrir en el navegador:

- **Interfaz:** http://127.0.0.1:5000/

## API REST (resumen)

Todas las respuestas de error pertinentes devuelven JSON con `ok: false` y el mensaje en `error` cuando aplica.

| Método | Ruta | Descripción |
|--------|------|-------------|
| `GET` | `/` | Sirve la página principal |
| `GET` | `/api/catalogo` | Lista el catálogo (id, nombre, precio, stock) |
| `GET` | `/api/carrito` | Estado del carrito: ítems, total y cantidad de líneas |
| `POST` | `/api/carrito/agregar` | Cuerpo JSON: `id_producto`, `cantidad` |
| `DELETE` | `/api/carrito/eliminar/<id_producto>` | Quita ese producto del carrito |
| `POST` | `/api/carrito/vaciar` | Vacía el carrito |
| `GET` | `/api/pedidos` | Lista pedidos (más recientes primero) |
| `POST` | `/api/pedidos/generar` | Cuerpo JSON: `cliente`; vacía el carrito tras crear el pedido |
| `POST` | `/api/pedidos/<id>/confirmar` | Confirma: descuenta stock |
| `POST` | `/api/pedidos/<id>/cancelar` | Cancela: si estaba confirmado, repone stock |

**Ejemplo** — agregar al carrito:

```bash
curl -s -X POST http://127.0.0.1:5000/api/carrito/agregar \
  -H "Content-Type: application/json" \
  -d '{"id_producto": 1, "cantidad": 2}'
```

## Comportamiento y limitaciones

- **Datos en memoria:** catálogo precargado, carrito único global y lista de pedidos se pierden al detener el proceso.
- **Un solo proceso:** varios navegadores o pestañas comparten el mismo carrito y pedidos del servidor que está corriendo.
- **`tienda.py` en solitario:** se puede ejecutar `python tienda.py` para ver el flujo de ejemplo por consola descrito en el propio archivo.

## Contexto académico

Proyecto de **Testing de Software** — Programación Orientada a Objetos en Python (`tienda.py`) con capa Flask para demostración y pruebas vía web/API.
