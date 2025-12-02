# Jenkins Pipeline Setup Guide - Step by Step

## Prerequisites

### 1. Install Jenkins
**Windows:**
- Download Jenkins from https://www.jenkins.io/download/
- Run the installer (jenkins.msi)
- Follow the installation wizard
- Default port: http://localhost:8080

**Initial Setup:**
1. Open browser and go to `http://localhost:8080`
2. Copy the initial admin password from:
   - Windows: `C:\Program Files\Jenkins\secrets\initialAdminPassword`
3. Paste the password and click Continue
4. Select "Install suggested plugins"
5. Create your first admin user
6. Click "Save and Finish"

### 2. Install Required Software on Jenkins Server

**Python:**
- Download Python 3.9+ from https://www.python.org/downloads/
- During installation, check "Add Python to PATH"
- Verify: Open cmd and type `python --version`

**Git:**
- Download from https://git-scm.com/download/win
- Install with default settings
- Verify: `git --version`

**Docker (Optional, for Docker stage):**
- Download Docker Desktop from https://www.docker.com/products/docker-desktop
- Install and restart computer
- Verify: `docker --version`

## Step-by-Step Jenkins Configuration

### Step 1: Install Required Jenkins Plugins

1. Go to Jenkins Dashboard
2. Click **Manage Jenkins** (left sidebar)
3. Click **Manage Plugins**
4. Click **Available** tab
5. Search and install these plugins:
   - **Pipeline** (should be pre-installed)
   - **Git plugin** (should be pre-installed)
   - **Docker Pipeline** (if using Docker)
   - **Workspace Cleanup Plugin**
   - **Email Extension Plugin** (for notifications)
6. Check "Restart Jenkins when installation is complete"
7. Wait for Jenkins to restart

### Step 2: Configure Global Tools

1. Go to **Manage Jenkins** → **Global Tool Configuration**

**Configure Git:**
- Scroll to **Git** section
- Name: `Default`
- Path to Git executable: `C:\Program Files\Git\bin\git.exe` (or leave auto)
- Click **Save**

**Configure Python (if needed):**
- You may need to add Python to system PATH
- Or configure it in Jenkins environment variables

### Step 3: Push Your Code to Git Repository

**Option A: GitHub/GitLab/Bitbucket**
1. Create a new repository on GitHub
2. Open cmd in your project folder:
```cmd
cd Sign_language_translation-main
git init
git add .
git commit -m "Initial commit with Jenkins pipeline"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

**Option B: Local Git Repository (for testing)**
```cmd
cd Sign_language_translation-main
git init
git add .
git commit -m "Initial commit"
```

### Step 4: Create Jenkins Pipeline Job

1. Go to Jenkins Dashboard
2. Click **New Item** (top left)
3. Enter job name: `Sign-Language-Translation-Pipeline`
4. Select **Pipeline**
5. Click **OK**

### Step 5: Configure Pipeline Job

**General Section:**
- Description: `CI/CD pipeline for Sign Language Translation app`
- Check **GitHub project** (if using GitHub)
  - Project url: `https://github.com/YOUR_USERNAME/YOUR_REPO/`

**Build Triggers (Optional):**
- Check **Poll SCM** for automatic builds
- Schedule: `H/5 * * * *` (checks every 5 minutes)
- OR check **GitHub hook trigger** for push events

**Pipeline Section:**
- Definition: Select **Pipeline script from SCM**
- SCM: Select **Git**
- Repository URL: 
  - Remote: `https://github.com/YOUR_USERNAME/YOUR_REPO.git`
  - OR Local: `file:///C:/path/to/Sign_language_translation-main`
- Credentials: 
  - Click **Add** → **Jenkins**
  - Kind: Username with password
  - Username: Your GitHub username
  - Password: Your GitHub personal access token
  - ID: `github-credentials`
  - Click **Add**
  - Select the credential you just created
- Branch Specifier: `*/main` (or `*/develop` for staging)
- Script Path: `Jenkinsfile`
- Uncheck **Lightweight checkout** (recommended)

Click **Save**

### Step 6: Prepare Your Project

**Ensure these files exist in your repository:**
```
Sign_language_translation-main/
├── Jenkinsfile
├── app.py
├── main.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── final_sign_language_model_v3.h5  ← IMPORTANT!
├── templates/
│   └── index.html
└── tests/
    ├── __init__.py
    └── test_app.py
```

**Important:** Make sure your ML model file `final_sign_language_model_v3.h5` is in the repository!

### Step 7: Run Your First Build

1. Go to your pipeline job page
2. Click **Build Now** (left sidebar)
3. Watch the build progress:
   - Click on the build number (e.g., #1)
   - Click **Console Output** to see logs
   - OR view the **Pipeline Stage View** on the job page

### Step 8: Understanding Build Results

**Stage View:**
- Green = Success
- Red = Failed
- Gray = Skipped
- Blue = In Progress

**Common First-Time Issues:**

**Issue 1: Python not found**
```
Solution:
1. Manage Jenkins → Configure System
2. Scroll to Global properties
3. Check "Environment variables"
4. Add: Name: PATH, Value: C:\Python39;C:\Python39\Scripts;%PATH%
5. Save and rebuild
```

**Issue 2: Model file not found**
```
Solution:
- Ensure final_sign_language_model_v3.h5 is committed to Git
- Check file size (GitHub has 100MB limit)
- For large files, use Git LFS:
  git lfs install
  git lfs track "*.h5"
  git add .gitattributes
  git add final_sign_language_model_v3.h5
  git commit -m "Add model with LFS"
  git push
```

**Issue 3: Permission denied**
```
Solution (Windows):
- Run Jenkins as Administrator
- Or adjust folder permissions
```

### Step 9: Set Up Branch Strategy (Optional)

**For Team Development:**

1. Create `develop` branch:
```cmd
git checkout -b develop
git push -u origin develop
```

2. Create second pipeline job:
   - Name: `Sign-Language-Translation-Staging`
   - Branch: `*/develop`
   - This will auto-deploy to staging

3. Create third pipeline job:
   - Name: `Sign-Language-Translation-Production`
   - Branch: `*/main`
   - This requires manual approval

### Step 10: Configure Notifications (Optional)

**Email Notifications:**
1. Manage Jenkins → Configure System
2. Scroll to **Extended E-mail Notification**
3. SMTP server: `smtp.gmail.com`
4. SMTP Port: `465`
5. Add credentials (Gmail app password)
6. Default recipients: `your-email@example.com`

**Add to Jenkinsfile post section:**
```groovy
post {
    success {
        emailext (
            subject: "✅ Build Success: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
            body: "The build completed successfully!",
            to: "your-email@example.com"
        )
    }
    failure {
        emailext (
            subject: "❌ Build Failed: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
            body: "The build failed. Check console output.",
            to: "your-email@example.com"
        )
    }
}
```

## Testing the Pipeline

### Test 1: Trigger Manual Build
1. Click **Build Now**
2. Verify all stages pass
3. Check Console Output for any warnings

### Test 2: Test Git Integration
1. Make a small change to app.py
2. Commit and push:
```cmd
git add app.py
git commit -m "Test Jenkins trigger"
git push
```
3. Jenkins should automatically detect and build (if polling enabled)

### Test 3: Test Failure Handling
1. Intentionally break something (e.g., syntax error)
2. Push the change
3. Verify Jenkins marks build as failed
4. Fix the issue and push again
5. Verify Jenkins recovers

## Monitoring and Maintenance

### View Build History
- Dashboard → Your Job → Build History
- Click any build number to see details

### View Test Reports
- Build page → Test Result
- Coverage reports in workspace

### Clean Old Builds
- Job Configuration → Discard old builds
- Strategy: Keep last 10 builds

### Backup Jenkins
- Manage Jenkins → ThinBackup (install plugin)
- Or manually backup: `C:\Program Files\Jenkins\`

## Troubleshooting Commands

**Check Python in Jenkins:**
```groovy
pipeline {
    agent any
    stages {
        stage('Test') {
            steps {
                bat 'python --version'
                bat 'pip --version'
            }
        }
    }
}
```

**Check Git in Jenkins:**
```groovy
pipeline {
    agent any
    stages {
        stage('Test') {
            steps {
                bat 'git --version'
            }
        }
    }
}
```

**Test Virtual Environment:**
```groovy
pipeline {
    agent any
    stages {
        stage('Test') {
            steps {
                bat '''
                    python -m venv test_venv
                    call test_venv\\Scripts\\activate.bat
                    pip list
                '''
            }
        }
    }
}
```

## Next Steps

1. ✅ Set up automated testing
2. ✅ Configure deployment to staging/production
3. ✅ Add code quality gates
4. ✅ Set up monitoring and alerts
5. ✅ Document deployment procedures
6. ✅ Train team on pipeline usage

## Quick Reference

**Jenkins URLs:**
- Dashboard: http://localhost:8080
- Job: http://localhost:8080/job/Sign-Language-Translation-Pipeline/
- Build: http://localhost:8080/job/Sign-Language-Translation-Pipeline/1/

**Important Directories:**
- Jenkins Home: `C:\Program Files\Jenkins\`
- Workspace: `C:\Program Files\Jenkins\workspace\Sign-Language-Translation-Pipeline\`
- Logs: `C:\Program Files\Jenkins\logs\`

**Useful Jenkins CLI Commands:**
```cmd
# Restart Jenkins
http://localhost:8080/restart

# Reload configuration
http://localhost:8080/reload
```

## Support

If you encounter issues:
1. Check Console Output in Jenkins
2. Review Jenkins system log: Manage Jenkins → System Log
3. Check this guide's Troubleshooting section
4. Jenkins documentation: https://www.jenkins.io/doc/
