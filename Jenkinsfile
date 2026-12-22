pipeline {
  agent any
  stages {
    stage('Build images') {
      steps { sh 'docker compose build' }
    }
    stage('Trivy scan') {
      steps { sh 'docker compose config --images | xargs -n1 docker run --rm -v /var/run/docker.sock:/var/run/docker.sock aquasec/trivy image --severity HIGH,CRITICAL --exit-code 0' }
    }
    stage('Push to ECR') {
      steps {
        sh '''
          aws ecr get-login-password --region eu-north-1 | docker login --username AWS --password-stdin 704834317224.dkr.ecr.eu-north-1.amazonaws.com
          for s in frontend product-service cart-service order-service; do
            docker tag e-commerce-pipeline-$s 704834317224.dkr.ecr.eu-north-1.amazonaws.com/ecommerce/$s:latest
            docker push 704834317224.dkr.ecr.eu-north-1.amazonaws.com/ecommerce/$s:latest
          done
        '''
      }
    }
    stage('Deploy') {
      steps { sh 'docker compose up -d' }
    }
    stage('Check') {
      steps { sh 'docker compose ps' }
    }
  }
}
