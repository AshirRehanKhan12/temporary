pipeline {
    agent any

    environment {
        DOCKER_IMAGE = "ashirrehan1/cicd-build-predictor"
        IMAGE_TAG    = "${BUILD_NUMBER}"
    }

    stages {
        stage('Build Docker Image') {
            steps {
                sh 'docker build -t ${DOCKER_IMAGE}:${IMAGE_TAG} -t ${DOCKER_IMAGE}:latest .'
            }
        }

        stage('Push Docker Image') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-creds',
                    usernameVariable: 'DOCKER_USER',
                    passwordVariable: 'DOCKER_PASS'
                )]) {
                    sh 'echo "$DOCKER_PASS" | docker login -u "$DOCKER_USER" --password-stdin'
                    sh 'docker push ${DOCKER_IMAGE}:${IMAGE_TAG}'
                    sh 'docker push ${DOCKER_IMAGE}:latest'
                }
            }
        }

        stage('Deploy Application') {
            steps {
                sh 'mkdir -p ./test/input ./test/output'
                sh 'docker compose up --abort-on-container-exit'
            }
        }
    }

    post {
        always {
            sh 'docker logout'
        }
    }
}
