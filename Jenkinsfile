pipeline {
    agent any
    
    environment {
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
        
        stage('Lint') {
            steps {
                script {
                    if (isUnix()) {
                        sh '''
                            . venv/bin/activate
                            flake8 app/ --count --max-complexity=10 --max-line-length=127 --statistics
                        '''
                    } else {
                        bat '''
                            call venv\\Scripts\\activate.bat
                            flake8 app\\ --count --max-complexity=10 --max-line-length=127 --statistics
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
                            mkdir -p test-results
                            pytest tests/ -v --cov=app --cov-report=xml --cov-report=html --junitxml=test-results/junit.xml
                        '''
                    } else {
                        bat '''
                            call venv\\Scripts\\activate.bat
                            if not exist test-results mkdir test-results
                            pytest tests/ -v --cov=app --cov-report=xml --cov-report=html --junitxml=test-results\\junit.xml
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
                    docker.image("${env.DOCKER_IMAGE}").withRun('-e TASK_API_TOKEN=ci-test-token -p 8000:8000') {
                        if (isUnix()) {
                            sh '''
                            ready=0
                            for attempt in $(seq 1 10); do
                                if curl -fsS http://localhost:8000/health; then ready=1; break; fi
                                sleep 2
                            done
                            test "$ready" -eq 1
                            curl -fsS http://localhost:8000/ | grep -q "Task Manager"
                            curl -fsS -H "Authorization: Bearer ci-test-token" http://localhost:8000/tasks
                        '''
                        } else {
                            bat '''
                            @echo off
                            set /a attempts=0
                            :wait_for_service
                            curl -fsS http://localhost:8000/health >NUL
                            if %ERRORLEVEL% EQU 0 goto service_ready
                            set /a attempts+=1
                            if %attempts% GEQ 10 exit /b 1
                            timeout /t 2 /nobreak >NUL
                            goto wait_for_service
                            :service_ready
                            curl -fsS http://localhost:8000/ | findstr /C:"Task Manager" >NUL
                            if %ERRORLEVEL% NEQ 0 exit /b 1
                            curl -fsS -H "Authorization: Bearer ci-test-token" http://localhost:8000/tasks
                        '''
                        }
                    }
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
        }
        
        unstable {
            echo '⚠️ BUILD INSTÁVEL!'
        }
    }
}
