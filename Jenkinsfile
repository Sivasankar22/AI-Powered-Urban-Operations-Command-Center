pipeline {
    agent any
    
    environment {
        DOCKER_REGISTRY = ''
        IMAGE_NAME = 'uocc-app'
        PUBLIC_IP = sh(script: 'curl -s ifconfig.me', returnStdout: true).trim()
    }
    
    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out code...'
                checkout scm
            }
        }
        
        stage('Update IP Address') {
            steps {
                script {
                    echo "Updating IP address to: ${env.PUBLIC_IP}"
                    // Update frontend
                    sh '''
                        cd frontend_reactjs/src
                        find . -name 'api.js' -exec sed -i "s/[0-9]\{1,3\}\.[0-9]\{1,3\}\.[0-9]\{1,3\}\.[0-9]\{1,3\}/${PUBLIC_IP}/g" {} +
                    '''
                    // Update backend
                    sh '''
                        cd backend_java
                        find . -type f \( -name '*.properties' -o -name '*.java' -o -name '*.xml' -o -name '*.yml' \) -exec sed -i "s/[0-9]\{1,3\}\.[0-9]\{1,3\}\.[0-9]\{1,3\}\.[0-9]\{1,3\}:8080/${PUBLIC_IP}:8080/g" {} +
                    '''
                }
            }
        }
        
        stage('Build Backend Services') {
            steps {
                echo 'Building backend services...'
                script {
                    sh '''
                        cd backend_java
                        for service in */; do
                            if [ -f "${service}pom.xml" ]; then
                                echo "Building $service"
                                cd "$service"
                                mvn clean package -DskipTests
                                cd ..
                            fi
                        done
                    '''
                }
            }
        }
        
        stage('Build Frontend') {
            steps {
                echo 'Building frontend...'
                script {
                    sh '''
                        cd frontend_reactjs
                        npm install
                        npm run build
                    '''
                }
            }
        }
        
        stage('Build Docker Images') {
            steps {
                echo 'Building Docker images...'
                sh 'docker-compose build'
            }
        }
        
        stage('Stop Old Containers') {
            steps {
                echo 'Stopping old containers...'
                sh 'docker-compose down || true'
            }
        }
        
        stage('Deploy') {
            steps {
                echo 'Deploying application...'
                sh 'docker-compose up -d'
            }
        }
        
        stage('Health Check') {
            steps {
                echo 'Performing health check...'
                script {
                    sh '''
                        sleep 30
                        curl -f http://localhost:8080/actuator/health || echo "Backend health check failed"
                        curl -f http://localhost:3000 || echo "Frontend health check failed"
                    '''
                }
            }
        }
    }
    
    post {
        success {
            echo 'Pipeline succeeded!'
        }
        failure {
            echo 'Pipeline failed!'
        }
        always {
            echo 'Cleaning up...'
            sh 'docker system prune -f || true'
        }
    }
}
