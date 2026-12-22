pipeline {
  agent any
  stages {
    stage('Build images') {
      steps { sh 'docker compose build' }
    }
    stage('Trivy scan') {
      steps { sh 'docker compose config --images | xargs -n1 docker run --rm -v /var/run/docker.sock:/var/run/docker.sock aquasec/trivy image --severity HIGH,CRITICAL --exit-code 0' }
    }
    stage('Deploy') {
      steps { sh 'docker compose up -d' }
    }
    stage('Check') {
      steps { sh 'docker compose ps' }
    }
  }
}
