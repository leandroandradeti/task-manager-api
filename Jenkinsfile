pipeline {
    agent any
    
    environment {
        PYTHON_VERSION = '3.11'
        PROJECT_NAME = 'task-manager-api'
        DOCKER_IMAGE = "task-manager-api:${env.BUILD_NUMBER}"
    }
    
    stages {
        stage('Checkout') {
            steps {
                echo '📥 Fazendo checkout do código...'
                checkout scm
            }
        }
        
        stage('Setup Environment') {
            steps {
                echo '🐍 Configurando ambiente Python...'
                script {
                    if (isUnix()) {
                        sh '''
                            python3 -m venv venv
                            . venv/bin/activate
                            pip install --upgrade pip
                            pip install -r requirements.txt
                        '''
                    } else {
                        bat '''
                            python -m venv venv
                            call venv\\Scripts\\activate.bat
                            pip install --upgrade pip
                            pip install -r requirements.txt
                        '''
                    }
                }
            }
        }
        
        stage('Code Quality') {
            steps {
                echo '🔍 Analisando qualidade do código...'
                script {
                    if (isUnix()) {
                        sh '''
                            . venv/bin/activate
                            flake8 app/ --count --select=E9,F63,F7,F82 --show-source --statistics || true
                            flake8 app/ --count --max-complexity=10 --max-line-length=127 --statistics || true
                        '''
                    } else {
                        bat '''
                            call venv\\Scripts\\activate.bat
                            flake8 app\\ --count --select=E9,F63,F7,F82 --show-source --statistics || exit 0
                            flake8 app\\ --count --max-complexity=10 --max-line-length=127 --statistics || exit 0
                        '''
                    }
                }
            }
        }
        
        stage('Run Tests') {
            steps {
                echo '✅ Executando testes...'
                script {
                    if (isUnix()) {
                        sh '''
                            . venv/bin/activate
                            pytest tests/ -v --cov=app --cov-report=xml --cov-report=html
                        '''
                    } else {
                        bat '''
                            call venv\\Scripts\\activate.bat
                            pytest tests/ -v --cov=app --cov-report=xml --cov-report=html
                        '''
                    }
                }
            }
        }
        
        stage('Build Docker Image') {
            when {
                branch 'main'
            }
            steps {
                echo '🐋 Construindo imagem Docker...'
                script {
                    docker.build("${env.DOCKER_IMAGE}")
                }
            }
        }
        
        stage('Test Docker Image') {
            when {
                branch 'main'
            }
            steps {
                echo '🧪 Testando imagem Docker...'
                script {
                    docker.image("${env.DOCKER_IMAGE}").inside {
                        if (isUnix()) {
                            sh 'curl -f http://localhost:8000/health || exit 1'
                        } else {
                            bat 'curl -f http://localhost:8000/health || exit 1'
                        }
                    }
                }
            }
        }
        
        stage('Deploy to Staging') {
            when {
                branch 'develop'
            }
            steps {
                echo '🚀 Deploy para Staging...'
                script {
                    // Aqui você colocaria o comando de deploy real
                    echo 'Deploy para ambiente de staging seria executado aqui'
                    // Exemplo: sh './deploy-staging.sh'
                }
            }
        }
        
        stage('Deploy to Production') {
            when {
                branch 'main'
            }
            steps {
                echo '🚀 Deploy para Produção...'
                input message: 'Deploy para produção?', ok: 'Deploy!'
                script {
                    // Aqui você colocaria o comando de deploy real
                    echo 'Deploy para produção seria executado aqui'
                    // Exemplo: sh './deploy-prod.sh'
                }
            }
        }
    }
    
    post {
        always {
            echo '📊 Gerando relatórios...'
            // Publicar relatórios de testes
            junit allowEmptyResults: true, testResults: '**/test-results/*.xml'
            
            // Publicar cobertura de código
            publishHTML([
                reportDir: 'htmlcov',
                reportFiles: 'index.html',
                reportName: 'Coverage Report',
                allowMissing: true
            ])
            
            // Limpar workspace
            cleanWs()
        }
        
        success {
            echo '✅ BUILD PASSOU! Pipeline executado com sucesso!'
            // Aqui você pode adicionar notificações
            // slackSend color: 'good', message: "Build #${env.BUILD_NUMBER} passou!"
        }
        
        failure {
            echo '❌ BUILD FALHOU! Verifique os logs.'
            // emailext subject: "Build Falhou: ${env.JOB_NAME}",
            //          body: "Build #${env.BUILD_NUMBER} falhou.",
            //          to: 'team@example.com'
        }
        
        unstable {
            echo '⚠️ BUILD INSTÁVEL!'
        }
    }
}
