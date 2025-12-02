# Jenkins Pipeline - Quick Start (5 Minutes)

## Fastest Way to Get Started

### 1. Install Jenkins (2 minutes)
```
1. Download: https://www.jenkins.io/download/
2. Run installer
3. Open: http://localhost:8080
4. Copy password from: C:\Program Files\Jenkins\secrets\initialAdminPassword
5. Install suggested plugins
6. Create admin user
```

### 2. Create Pipeline Job (1 minute)
```
1. Jenkins Dashboard → New Item
2. Name: "Sign-Language-Pipeline"
3. Type: Pipeline
4. Click OK
```

### 3. Configure Job (1 minute)
```
Pipeline section:
- Definition: "Pipeline script from SCM"
- SCM: "Git"
- Repository URL: "file:///C:/path/to/Sign_language_translation-main"
  (Replace with your actual path)
- Branch: "*/main"
- Script Path: "Jenkinsfile"
- Save
```

### 4. Initialize Git (30 seconds)
```cmd
cd Sign_language_translation-main
git init
git add .
git commit -m "Initial commit"
```

### 5. Run Build (30 seconds)
```
1. Click "Build Now"
2. Watch the stages execute
3. Done!
```

## That's It!

Your pipeline is now running. Check the Console Output to see progress.

## What Happens Next?

The pipeline will:
1. ✅ Checkout your code
2. ✅ Set up Python environment
3. ✅ Install dependencies
4. ✅ Run code quality checks
5. ✅ Scan for security issues
6. ✅ Validate ML model
7. ✅ Run tests
8. ✅ Build Docker image (if Docker installed)

## Common First Build Issues

**"Python not found"**
- Add Python to PATH in Windows
- Restart Jenkins

**"Model file not found"**
- Ensure `final_sign_language_model_v3.h5` exists in your folder
- Commit it to Git

**"Git not found"**
- Install Git from https://git-scm.com
- Restart Jenkins

## View Results

- **Stage View**: See which stages passed/failed
- **Console Output**: Detailed logs
- **Test Results**: Click on build → Test Result

## Make Changes

1. Edit any file (e.g., app.py)
2. Commit: `git add . && git commit -m "Update"`
3. Click "Build Now" in Jenkins
4. Watch it rebuild automatically

## Need More Help?

See `JENKINS_SETUP_GUIDE.md` for detailed instructions.
