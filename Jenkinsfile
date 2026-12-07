pipeline {
    agent any

    environment {
    BASE_API_URL  = 'https://automationexercise.com/api'
    USER_EMAIL    = credentials('ecommerce-user-email')
    USER_PASSWORD = credentials('ecommerce-user-password')
}

    stages {
        stage('Setup') {
            steps {
                sh 'python3 -m venv venv && . venv/bin/activate && pip install -r requirements.txt'
            }
        }

        stage('API Tests') {
            steps {
                sh '. venv/bin/activate && pytest -m api --html=reports/api_report.html --self-contained-html'
            }
        }
    }
    post {
    always {
        archiveArtifacts artifacts: 'reports/*.html, logs/*.log', allowEmptyArchive: true
    }
}
}