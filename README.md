# ci-demo

API pequeña en Python (Flask) creada para practicar integración continua con
**GitHub Actions** y **Jenkins**.

## Endpoints

- `GET /` devuelve un mensaje de estado.
- `GET /suma?a=2&b=3` devuelve la suma de `a` y `b`.

## Ejecutar localmente

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m pytest -v
python app.py
```

## Pipelines

Los dos pipelines ejecutan las mismas etapas: clonar, instalar dependencias,
pruebas, construcción (`dist/app.zip`) y simulación de despliegue.

- GitHub Actions: `.github/workflows/ci.yml`
- Jenkins: `Jenkinsfile` (imagen con Python en `jenkins/Dockerfile`)
