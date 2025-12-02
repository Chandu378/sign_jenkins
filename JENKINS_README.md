# Jenkins Pipeline Documentation

## Overview
This Jenkins pipeline automates the CI/CD process for the Sign Language Translation application.

## Pipeline Stages

### 1. Checkout
- Pulls the latest code from the repository

### 2. Setup Environment
- Creates a Python virtual environment
- Upgrades pip to the latest version

### 3. Install Dependencies
- Installs all required Python packages from requirements.txt

### 4. Code Quality Check
- Runs pylint for code quality analysis
- Runs flake8 for style guide enforcement

### 5. Security Scan
- Uses safety to check for known security vulnerabilities
- Uses bandit to identify security issues in Python code

### 6. Validate Model
- Verifies the ML model file exists
- Loads the model to ensure it's valid

### 7. Unit Tests
- Runs pytest with coverage reporting
- Generates XML and HTML coverage reports

### 8. Build Docker Image
- Builds a Docker image (if Dockerfile exists)
- Tags with build number

### 9. Integration Tests
- Runs integration tests if available

### 10. Deploy to Staging
- Deploys to staging environment (develop branch only)

### 11. Deploy to Production
- Requires manual approval
- Deploys to production (main branch only)

## Prerequisites

### Jenkins Setup
1. Install Jenkins plugins:
   - Pipeline
   - Git
   - Docker Pipeline (if using Docker)
   - Workspace Cleanup

2. Configure Jenkins credentials:
   - Git repository access
   - Docker registry credentials (if applicable)
   - Deployment server credentials

### Environment Variables
Set these in Jenkins configuration:
- `PYTHON_VERSION`: Python version to use (default: 3.9)
- `VENV_DIR`: Virtual environment directory (default: venv)
- `MODEL_FILE`: ML model filename

## Usage

### Creating a Jenkins Job
1. Create a new Pipeline job in Jenkins
2. Configure SCM to point to your repository
3. Set the script path to `Jenkinsfile`
4. Save and run

### Branch Strategy
- `develop` branch: Automatically deploys to staging
- `main` branch: Requires approval for production deployment
- Other branches: Run tests only

## Customization

### Adding Deployment Steps
Edit the Deploy stages in Jenkinsfile:
```groovy
stage('Deploy to Production') {
    steps {
        // Add your deployment commands here
        sh 'scp -r * user@server:/path/to/app'
        sh 'ssh user@server "systemctl restart app"'
    }
}
```

### Adding Notifications
Add to the `post` section:
```groovy
post {
    success {
        emailext (
            subject: "Build Successful: ${env.JOB_NAME}",
            body: "Build ${env.BUILD_NUMBER} completed successfully",
            to: "team@example.com"
        )
    }
}
```

## Troubleshooting

### Common Issues

1. **Python not found**
   - Ensure Python is installed on Jenkins agent
   - Add Python to PATH in Jenkins configuration

2. **Model file not found**
   - Verify model file is committed to repository
   - Check MODEL_FILE environment variable

3. **Docker build fails**
   - Ensure Docker is installed on Jenkins agent
   - Verify Docker daemon is running
   - Check Dockerfile syntax

4. **Tests fail**
   - Review test output in Jenkins console
   - Run tests locally to reproduce
   - Check test dependencies in requirements.txt

## Maintenance

- Regularly update dependencies in requirements.txt
- Review and update security scan results
- Monitor pipeline execution times
- Archive old builds to save space
