pipeline {
    agent { label 'sp23-bcs-025-linux' }
    triggers { pollSCM('H/2 * * * *') }
    stages {
        stage('Checkout') {
            steps { checkout scm }
        }
        stage('Environment Check') {
            steps {
                echo "Job: ${env.JOB_NAME}"
                echo "Build number: ${env.BUILD_NUMBER}"
                echo "Agent: ${env.NODE_NAME}"
                sh 'hostname && pwd'
            }
        }
        stage('Install Dependencies') {
            steps {
                sh 'python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt'
            }
        }
        stage('Test') {
            steps {
                catchError(buildResult: 'FAILURE', stageResult: 'FAILURE') {
                    sh 'mkdir -p reports && . .venv/bin/activate && pytest --junitxml=reports/junit.xml'
                }
            }
        }
        stage('Generate Report') {
            steps { sh '. .venv/bin/activate && python generate_report.py' }
        }
        stage('Archive Artifacts') {
            steps { archiveArtifacts artifacts: 'reports/**', allowEmptyArchive: true }
        }
        stage('Send Report') {
            steps {
                sh 'curl -sS -X POST -H "Content-Type: application/json" --data @reports/report.json http://host.docker.internal:5001/report'
            }
        }
    }
}
