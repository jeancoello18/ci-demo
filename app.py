from flask import Flask, jsonify, request

app = Flask(__name__)


@app.get("/")
def inicio():
    return jsonify(mensaje="API de prueba funcionando")


@app.get("/suma")
def suma():
    a = request.args.get("a", type=float)
    b = request.args.get("b", type=float)
    if a is None or b is None:
        return jsonify(error="Debes enviar los parámetros numéricos a y b"), 400
    return jsonify(resultado=a + b)


if __name__ == "__main__":
    app.run(debug=True)
