"""Aplicación web Flask con Health Check para Render y Feature Flags de ConfigCat."""

from flask import Flask, jsonify, request

from main import RESTA_FLAG, Calculator, FeatureDisabledError, configcat_flag

app = Flask(__name__)


def get_calculator(flag_provider=configcat_flag) -> Calculator:
    """Crea una instancia de Calculator usando el proveedor de flags configurado."""
    return Calculator(flag_provider=flag_provider)


@app.route("/health", methods=["GET"])
def health():
    """Health Check verificado automáticamente por Render en cada despliegue."""
    return jsonify({"status": "ok", "service": "tests-and-build-tbd"}), 200


@app.route("/", methods=["GET"])
def home():
    """Ruta raíz informativa del servicio y estado de los toggles."""
    return jsonify(
        {
            "app": "Tests-and-Build-TBD",
            "endpoints": ["/health", "/api/flags", "/api/suma?a=2&b=3", "/api/resta?a=5&b=3"],
        }
    ), 200


@app.route("/api/flags", methods=["GET"])
def api_flags():
    """Expone el estado actual de los Feature Flags evaluados desde ConfigCat."""
    return jsonify({RESTA_FLAG: configcat_flag(RESTA_FLAG, False)}), 200


@app.route("/api/suma", methods=["GET"])
def api_suma():
    """Endpoint de suma (siempre disponible)."""
    a = int(request.args.get("a", 0))
    b = int(request.args.get("b", 0))
    calc = get_calculator()
    return jsonify({"operacion": "suma", "a": a, "b": b, "resultado": calc.suma(a, b)}), 200


@app.route("/api/resta", methods=["GET"])
def api_resta():
    """Endpoint de resta protegido por Feature Flag `resta_enabled` (Issue #3)."""
    a = int(request.args.get("a", 0))
    b = int(request.args.get("b", 0))
    calc = get_calculator()
    try:
        resultado = calc.resta(a, b)
        return jsonify({"operacion": "resta", "a": a, "b": b, "resultado": resultado}), 200
    except FeatureDisabledError as exc:
        return jsonify({"error": str(exc), "flag": RESTA_FLAG, "enabled": False}), 403


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
