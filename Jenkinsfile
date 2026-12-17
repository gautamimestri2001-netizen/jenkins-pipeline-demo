pipeline {
    agent any

    environment {
        IMAGE = "demo-app:${env.BUILD_NUMBER}"
    }

    stages {
        stage('Test') {
            steps {
                sh 'python3 -m unittest -v'
            }
        }
        stage('Docker Build') {
            steps {
                sh 'docker build -t $IMAGE .'
            }
        }
        stage('Run') {
            steps {
                sh 'docker run -d --name demo-app -p 8000:8000 $IMAGE'
            }
        }
        stage('Health Check') {
            steps {
                sh 'curl --fail --retry 5 --retry-delay 2 --retry-all-errors http://localhost:8000/health'
            }
        }
    }

    post {
        always {
            sh 'docker rm -f demo-app || true'
        }
    }
}
