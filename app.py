"""
app.py — Capa Flask sobre tienda.py
Expone la lógica de negocio como API REST + sirve el frontend.
"""

# pyrefly: ignore [missing-import]
from flask import Flask, jsonify, request, render_template
from tienda import Tienda, Producto, Carrito, Pedido

app = Flask(__name__)

# ── Estado global de la sesión (en memoria) ──────────────────────────────────
tienda = Tienda("TechStore")
tienda.agregar_producto(Producto(1, "Teclado Mecánico",  45000.0, 10))
tienda.agregar_producto(Producto(2, "Mouse Inalámbrico", 18000.0,  5))
tienda.agregar_producto(Producto(3, 'Monitor 24"',      120000.0,  3))
tienda.agregar_producto(Producto(4, "Auriculares USB",   32000.0,  8))
tienda.agregar_producto(Producto(5, "Webcam HD",         25000.0,  4))
tienda.agregar_producto(Producto(6, "Hub USB-C",         12000.0,  0))

carrito  = Carrito()
pedidos  = []   # lista de objetos Pedido


# ── Helpers ───────────────────────────────────────────────────────────────────
def producto_dict(p):
    return {"id": p.id_producto, "nombre": p.nombre,
            "precio": p.precio, "stock": p.stock}

def item_dict(item):
    return {"producto": producto_dict(item.producto),
            "cantidad": item.cantidad, "subtotal": item.subtotal}

def pedido_dict(p):
    return {"id": p.id_pedido, "cliente": p.cliente,
            "items": [item_dict(i) for i in p.items],
            "total": p.total, "estado": p.estado}


# ── Frontend ──────────────────────────────────────────────────────────────────
@app.route("/")
def index():
    return render_template("index.html")


# ── Catálogo ──────────────────────────────────────────────────────────────────
@app.route("/api/catalogo")
def get_catalogo():
    return jsonify([producto_dict(p) for p in tienda._catalogo.values()])


# ── Carrito ───────────────────────────────────────────────────────────────────
@app.route("/api/carrito")
def get_carrito():
    return jsonify({
        "items": [item_dict(i) for i in carrito.items],
        "total": carrito.total,
        "cantidad_items": carrito.cantidad_items
    })

@app.route("/api/carrito/agregar", methods=["POST"])
def agregar_al_carrito():
    data = request.json
    try:
        producto = tienda.buscar_producto(int(data["id_producto"]))
        carrito.agregar_producto(producto, int(data["cantidad"]))
        return jsonify({"ok": True})
    except (ValueError, KeyError) as e:
        return jsonify({"ok": False, "error": str(e)}), 400

@app.route("/api/carrito/eliminar/<int:id_producto>", methods=["DELETE"])
def eliminar_del_carrito(id_producto):
    try:
        carrito.eliminar_producto(id_producto)
        return jsonify({"ok": True})
    except ValueError as e:
        return jsonify({"ok": False, "error": str(e)}), 400

@app.route("/api/carrito/vaciar", methods=["POST"])
def vaciar_carrito():
    carrito.vaciar()
    return jsonify({"ok": True})


# ── Pedidos ───────────────────────────────────────────────────────────────────
@app.route("/api/pedidos")
def get_pedidos():
    return jsonify([pedido_dict(p) for p in reversed(pedidos)])

@app.route("/api/pedidos/generar", methods=["POST"])
def generar_pedido():
    data = request.json
    try:
        pedido = Pedido(carrito, data["cliente"])
        pedidos.append(pedido)
        carrito.vaciar()
        return jsonify({"ok": True, "pedido": pedido_dict(pedido)})
    except ValueError as e:
        return jsonify({"ok": False, "error": str(e)}), 400

@app.route("/api/pedidos/<int:id_pedido>/confirmar", methods=["POST"])
def confirmar_pedido(id_pedido):
    pedido = next((p for p in pedidos if p.id_pedido == id_pedido), None)
    if not pedido:
        return jsonify({"ok": False, "error": "Pedido no encontrado"}), 404
    try:
        pedido.confirmar()
        return jsonify({"ok": True})
    except ValueError as e:
        return jsonify({"ok": False, "error": str(e)}), 400

@app.route("/api/pedidos/<int:id_pedido>/cancelar", methods=["POST"])
def cancelar_pedido(id_pedido):
    pedido = next((p for p in pedidos if p.id_pedido == id_pedido), None)
    if not pedido:
        return jsonify({"ok": False, "error": "Pedido no encontrado"}), 404
    try:
        pedido.cancelar()
        return jsonify({"ok": True})
    except ValueError as e:
        return jsonify({"ok": False, "error": str(e)}), 400


# ── Arranque ──────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True, port=5000)
