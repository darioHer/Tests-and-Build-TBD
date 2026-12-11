"""Aplicación web Flask para exponer la calculadora y el endpoint de salud."""

from flask import Flask, jsonify, request

from main import Calculator

app = Flask(__name__)
calc = Calculator()


@app.route("/health", methods=["GET"])
def health():
    """Endpoint de Health Check utilizado por Render y monitoreo continuo."""
    return jsonify({"status": "ok", "service": "tests-and-build-tbd"}), 200


@app.route("/", methods=["GET"])
def home():
    """Ruta raíz informativa del servicio."""
    return jsonify(
        {
            "app": "Tests-and-Build-TBD",
            "endpoints": ["/health", "/api/suma?a=2&b=3"],
        }
    ), 200


@app.route("/api/suma", methods=["GET"])
def api_suma():
    """Endpoint para sumar dos enteros recibidos por query params."""
    a = int(request.args.get("a", 0))
    b = int(request.args.get("b", 0))
    return jsonify({"operacion": "suma", "a": a, "b": b, "resultado": calc.suma(a, b)}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
