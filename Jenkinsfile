pipeline {
    agent { label 'python' }
    options {
        timestamps()
        buildDiscarder(logRotator(numToKeepStr: '10'))
    }
    environment {
        IMAGE = 'python-flask-app'
        TAG   = "v${BUILD_NUMBER}"
    }
    stages {
        stage('1 Setup & Code Review') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install -r requirements.txt
                    flake8 app.py
                '''
            }
        }
        stage('2 Unit Test') {
            steps {
                sh '''
                    . venv/bin/activate
                    pytest --junitxml=report.xml
                '''
            }
            post {
                always {
                    junit 'report.xml'
                }
            }
        }
        stage('3 Build Docker Image') {
            steps {
                sh 'docker build -t ${IMAGE}:${TAG} .'
            }
        }
        stage('4 Deploy & Health Check') {
            steps {
                sh '''
                    docker rm -f python-app || true
                    docker run -d --name python-app -p 5000:5000 ${IMAGE}:${TAG}
                    sleep 5
                    curl -fsS http://localhost:5000/health
                '''
            }
        }
    }
}