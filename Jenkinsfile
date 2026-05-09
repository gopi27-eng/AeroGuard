pipeline {
    agent any 

    environment {
        DOCKER_IMAGE = "aeroguard-app"
    }

    stages {
        stage('Checkout') {
            steps {
                // Jenkins pulls your code from Git
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                // Jenkins builds the same image you just tested manually
                script {
                    sh "docker build -t ${DOCKER_IMAGE}:${env.BUILD_ID} ."
                }
            }
        }

        stage('Run Data Generator') {
            steps {
                // Jenkins runs the container to verify the logic works
                script {
                    sh "docker run --name aeroguard-run-${env.BUILD_ID} ${DOCKER_IMAGE}:${env.BUILD_ID}"
                }
            }
        }
        
        stage('Cleanup') {
            steps {
                // Keep the Jenkins workspace clean
                sh "docker rm aeroguard-run-${env.BUILD_ID}"
            }
        }
    }
}
        stage('Deploy to Kubernetes') {
            steps {
                script {
                    // This command tells your cluster to execute the data generation job
                    sh "kubectl apply -f k8s/job.yaml"
                }
            }
        }