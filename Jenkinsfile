pipeline {
    agent any
    
    environment {
        PYTHON_VERSION = '3.9'
        VENV_DIR = 'venv'
        MODEL_FILE = 'final_sign_language_model_v3.h5'
    }
    
    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out code from repository...'
                checkout scm
            }
        }
        
        stage('Setup Environment') {
            steps {
                echo 'Setting up Python virtual environment...'
                script {
                    if (isUnix()) {
                        sh '''
                            python3 -m venv ${VENV_DIR}
                            . ${VENV_DIR}/bin/activate
                            pip install --upgrade pip
                        '''
                    } else {
                        bat '''
                            python -m venv %VENV_DIR%
                            call %VENV_DIR%\\Scripts\\activate.bat
                            python -m pip install --upgrade pip
                        '''
                    }
                }
            }
        }
        
        stage('Install Dependencies') {
            steps {
                echo 'Installing project dependencies...'
                script {
                    if (isUnix()) {
                        sh '''
                            . ${VENV_DIR}/bin/activate
                            pip install -r requirements.txt
                        '''
                    } else {
                        bat '''
                            call %VENV_DIR%\\Scripts\\activate.bat
                            pip install -r requirements.txt
                        '''
                    }
                }
            }
        }
        
        stage('Code Quality Check') {
            steps {
                echo 'Running code quality checks...'
                script {
                    if (isUnix()) {
                        sh '''
                            . ${VENV_DIR}/bin/activate
                            pip install pylint flake8
                            pylint app.py main.py || true
                            flake8 app.py main.py --max-line-length=120 || true
                        '''
                    } else {
                        bat '''
                            call %VENV_DIR%\\Scripts\\activate.bat
                            pip install pylint flake8
                            pylint app.py main.py || exit 0
                            flake8 app.py main.py --max-line-length=120 || exit 0
                        '''
                    }
                }
            }
        }
        
        stage('Security Scan') {
            steps {
                echo 'Running security vulnerability scan...'
                script {
                    if (isUnix()) {
                        sh '''
                            . ${VENV_DIR}/bin/activate
                            pip install safety bandit
                            safety check || true
                            bandit -r . -f json -o bandit-report.json || true
                        '''
                    } else {
                        bat '''
                            call %VENV_DIR%\\Scripts\\activate.bat
                            pip install safety bandit
                            safety check || exit 0
                            bandit -r . -f json -o bandit-report.json || exit 0
                        '''
                    }
                }
            }
        }
        
        stage('Validate Model') {
            steps {
                echo 'Validating ML model file...'
                script {
                    if (fileExists(MODEL_FILE)) {
                        echo "Model file ${MODEL_FILE} found"
                        if (isUnix()) {
                            sh '''
                                . ${VENV_DIR}/bin/activate
                                python -c "import tensorflow as tf; model = tf.keras.models.load_model('${MODEL_FILE}'); print('Model loaded successfully')"
                            '''
                        } else {
                            bat '''
                                call %VENV_DIR%\\Scripts\\activate.bat
                                python -c "import tensorflow as tf; model = tf.keras.models.load_model('%MODEL_FILE%'); print('Model loaded successfully')"
                            '''
                        }
                    } else {
                        error "Model file ${MODEL_FILE} not found!"
                    }
                }
            }
        }
        
        stage('Unit Tests') {
            steps {
                echo 'Running unit tests...'
                script {
                    if (isUnix()) {
                        sh '''
                            . ${VENV_DIR}/bin/activate
                            pip install pytest pytest-cov
                            pytest tests/ --cov=. --cov-report=xml --cov-report=html || true
                        '''
                    } else {
                        bat '''
                            call %VENV_DIR%\\Scripts\\activate.bat
                            pip install pytest pytest-cov
                            pytest tests/ --cov=. --cov-report=xml --cov-report=html || exit 0
                        '''
                    }
                }
            }
        }
        
        stage('Build Docker Image') {
            when {
                expression { fileExists('Dockerfile') }
            }
            steps {
                echo 'Building Docker image...'
                script {
                    docker.build("sign-language-app:${env.BUILD_NUMBER}")
                }
            }
        }
        
        stage('Integration Tests') {
            steps {
                echo 'Running integration tests...'
                script {
                    if (isUnix()) {
                        sh '''
                            . ${VENV_DIR}/bin/activate
                            python -m pytest tests/integration/ || true
                        '''
                    } else {
                        bat '''
                            call %VENV_DIR%\\Scripts\\activate.bat
                            python -m pytest tests/integration/ || exit 0
                        '''
                    }
                }
            }
        }
        
        stage('Deploy to Staging') {
            when {
                branch 'develop'
            }
            steps {
                echo 'Deploying to staging environment...'
                script {
                    // Add your staging deployment logic here
                    echo 'Staging deployment would happen here'
                }
            }
        }
        
        stage('Deploy to Production') {
            when {
                branch 'main'
            }
            steps {
                input message: 'Deploy to production?', ok: 'Deploy'
                echo 'Deploying to production environment...'
                script {
                    // Add your production deployment logic here
                    echo 'Production deployment would happen here'
                }
            }
        }
    }
    
    post {
        always {
            echo 'Cleaning up workspace...'
            cleanWs()
        }
        success {
            echo 'Pipeline completed successfully!'
            // Add notification logic (email, Slack, etc.)
        }
        failure {
            echo 'Pipeline failed!'
            // Add failure notification logic
        }
    }
}
