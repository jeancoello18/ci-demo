from app import app


def test_inicio():
    respuesta = app.test_client().get("/")
    assert respuesta.status_code == 200
    assert respuesta.get_json()["mensaje"] == "API de prueba funcionando"


def test_suma():
    respuesta = app.test_client().get("/suma?a=2&b=3")
    assert respuesta.status_code == 200
    assert respuesta.get_json()["resultado"] == 5


def test_suma_sin_parametros():
    respuesta = app.test_client().get("/suma")
    assert respuesta.status_code == 400


def test_suma_valor_invalido():
    respuesta = app.test_client().get("/suma?a=hola&b=3")
    assert respuesta.status_code == 400
