pipeline {
    agent any

    options {
        // El clonado lo hacemos nosotros en la etapa 1 para que se vea en el Stage View
        skipDefaultCheckout(true)
    }

    triggers {
        // Jenkins corre en tu PC y GitHub no puede avisarle con un webhook,
        // así que Jenkins revisa el repositorio cada ~2 minutos buscando un push nuevo.
        pollSCM('H/2 * * * *')
    }

    stages {
        stage('1. Clonar repositorio') {
            steps {
                checkout scm
            }
        }

        stage('2. Instalar dependencias') {
            steps {
                sh '''
                    python3 -m venv .venv
                    . .venv/bin/activate
                    pip install -r requirements.txt
                '''
            }
        }

        stage('3. Ejecutar pruebas') {
            steps {
                sh '''
                    . .venv/bin/activate
                    python -m pytest -v --junitxml=report.xml
                '''
            }
            post {
                always {
                    junit allowEmptyResults: true, testResults: 'report.xml'
                }
            }
        }

        stage('4. Construir proyecto') {
            steps {
                sh '''
                    . .venv/bin/activate
                    python -m py_compile app.py
                    mkdir -p dist
                    python -m zipfile -c dist/app.zip app.py requirements.txt
                    python -m zipfile -l dist/app.zip
                '''
                archiveArtifacts artifacts: 'dist/*.zip', fingerprint: true
            }
        }

        stage('5. Simular despliegue') {
            steps {
                echo 'Despliegue realizado correctamente en ambiente de pruebas'
            }
        }
    }
}
