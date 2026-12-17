
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Checking out source code'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '"C:/Users/padma/AppData/Local/Programs/Python/Python315/python.exe" -m pip install pytest'
            }
        }

        stage('Unit Testing') {
            steps {
                bat '"C:/Users/padma/AppData/Local/Programs/Python/Python315/python.exe" -m pytest -v'
            }
        }
    }

    post {
        success {
            echo 'All tests passed successfully!'
        }

        failure {
            echo 'Unit testing failed!'
        }
    }
}
