pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
        disableConcurrentBuilds()
    }

    environment {
        PATH = "/usr/local/bin:/opt/homebrew/bin:${env.PATH}"
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Prepare') {
            steps {
                script {
                    env.DOCKER_HOST = sh(
                        script: "docker context inspect --format '{{.Endpoints.docker.Host}}'",
                        returnStdout: true
                    ).trim()

                    def commit = sh(
                        script: 'git rev-parse HEAD',
                        returnStdout: true
                    ).trim()

                    env.IMAGE = "stanislaw15/tp-exam:${commit}"
                }
            }
        }

        stage('Build') {
            steps {
                sh 'docker build --platform linux/amd64 -t "$IMAGE" .'
            }
        }

        stage('Test') {
            steps {
                sh 'docker run --rm --platform linux/amd64 "$IMAGE" python3 -m unittest -v'
            }
        }

        stage('Push') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub',
                        usernameVariable: 'DOCKER_USER',
                        passwordVariable: 'DOCKER_TOKEN'
                    )
                ]) {
                    sh '''
                        set +x
                        AUTH_DIR=$(mktemp -d)
                        trap 'rm -rf "$AUTH_DIR"' EXIT

                        printf '%s' "$DOCKER_TOKEN" |
                            docker --config "$AUTH_DIR" login \
                                -u "$DOCKER_USER" --password-stdin

                        docker --config "$AUTH_DIR" push "$IMAGE"
                    '''
                }
            }
        }
    }
}