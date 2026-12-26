pipeline {
    agent any

    environment {
        DATA_DIR = "${WORKSPACE}/data"
        JENKINS_NODE_COOKIE = "dontKillMe"
        APP_PORT = "5001"
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup') {
            steps {
                sh '''
                    python3 -m venv .venv
                    . .venv/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt pytest
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    . .venv/bin/activate
                    pytest -v
                '''
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    mkdir -p "${DATA_DIR}"
                    pkill -f "flask --app app run.*${APP_PORT}" || true
                    sleep 1
                    . .venv/bin/activate
                    nohup flask --app app run --host=0.0.0.0 --port=${APP_PORT} > app.log 2>&1 &
                    sleep 3
                '''
            }
        }

        stage('Verify') {
            steps {
                sh '''
                    curl -f http://127.0.0.1:${APP_PORT}/
                    echo "BUILD_NUMBER=${BUILD_NUMBER}" > version.txt
                '''
                archiveArtifacts artifacts: 'app.py,requirements.txt,version.txt', fingerprint: true
            }
        }
    }
}