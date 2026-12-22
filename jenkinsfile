pipeline {
  agent any
  stages {
    stage('Build images') {
      steps { sh 'docker compose build' }
    }
    stage('Deploy') {
      steps { sh 'docker compose up -d' }
    }
    stage('Check') {
      steps { sh 'docker compose ps' }
    }
  }
}
