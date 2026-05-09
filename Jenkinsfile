pipeline {
    agent any
    environment {
        DOCKER_IMAGE = "aeroguard-app"
        KUBECONFIG = "/root/.kube/k3s.yaml"
    }
    stages {
        stage('Checkout') {
            steps { checkout scm }
        }
        stage('Build Docker Image') {
            steps {
                script {
                    sh "docker build -t ${DOCKER_IMAGE}:latest ."
                }
            }
        }
        stage('Deploy to Kubernetes') {
            steps {
                script {
                    // This command deploys the aviation data job to the cluster
                    sh "kubectl apply -f k8s/job.yaml"
                }
            }
        }
    }
}