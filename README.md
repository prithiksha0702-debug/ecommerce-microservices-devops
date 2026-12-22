# E-Commerce Microservices DevOps Project

A small online shopping app called ShopEase, built as four microservices, with a Jenkins CI/CD pipeline that builds the images, scans them with Trivy, pushes them to Amazon ECR and deploys them.

The frontend is a static page served by nginx. Product, cart and order are three small Python Flask APIs. Docker Compose runs all four together.

## Architecture

```mermaid
flowchart LR
    B[Browser] --> F[Frontend - nginx on port 8080]
    F --> P[Product service - Flask on 5001]
    F --> C[Cart service - Flask on 5002]
    F --> O[Order service - Flask on 5003]
    P --> P1[(Product list in memory)]
    C --> C1[(Cart in memory)]
    O --> O1[(Orders in memory)]
```

How the pipeline works:

```mermaid
flowchart LR
    G[GitHub repo] --> J[Jenkins pipeline]
    J --> S1[1. Build images with Docker Compose]
    S1 --> S2[2. Trivy image scan]
    S2 --> S3[3. Push images to Amazon ECR]
    S3 --> S4[4. docker compose up -d]
    S4 --> S5[5. docker compose ps check]
```

## Technologies used

- Python Flask and flask-cors for the three APIs
- HTML, CSS and JavaScript for the frontend
- Docker and Docker Compose
- Jenkins (pipeline from SCM)
- Trivy for image scanning
- Amazon ECR (region eu-north-1)
- Git and GitHub
- nginx for serving the frontend

## Step by step implementation

1. Wrote the product service: a Flask app on port 5001 with GET /products returning a fixed list of six products, and GET /health.
2. Wrote the cart service: a Flask app on port 5002 with GET /cart, POST /cart to add a product (it adds 1 to the quantity if the product is already in the cart) and DELETE /cart to clear it. The cart is kept in a Python list in memory.
3. Wrote the order service: a Flask app on port 5003 with POST /orders, which takes the cart items, calculates the total and returns an order id with status Confirmed, and GET /orders to list them.
4. Wrote the frontend: one page with a product list, a cart and a Place Order button. The JavaScript calls the three APIs, shows the running total and sends the cart to the order service.
5. Added a Dockerfile to each service: python:3.12-slim, install requirements.txt, copy app.py, expose the service port. The frontend uses nginx:alpine and copies the HTML, CSS and JS into the nginx web folder.
6. Wrote docker-compose.yml so one command builds and starts all four containers: frontend on 8080, product on 5001, cart on 5002, order on 5003.
7. Created the four ECR repositories in eu-north-1 and wrote the Jenkinsfile with five stages: build the images with Docker Compose, scan them with Trivy (HIGH and CRITICAL), log in to ECR and push all four images tagged latest, bring the stack up with docker compose up -d, and check the containers with docker compose ps.
8. Ran the job in Jenkins and checked that the four images were in ECR and the containers were up.

Note on the frontend: the three API addresses are written at the top of frontend/script.js, so the page has to be built with the address of the machine that will serve the APIs.

## How to run the project

1. Clone the repo:
```
git clone https://github.com/prithiksha0702-debug/ecommerce-microservices-devops.git
cd ecommerce-microservices-devops
```
2. Open frontend/script.js and change the three addresses at the top to your own machine. If you are running it on your laptop, use this:
```
const PRODUCT_API = "http://localhost:5001";
const CART_API = "http://localhost:5002";
const ORDER_API = "http://localhost:5003";
```
If you are running it on a server, use the server public IP in place of localhost, and open ports 5001, 5002, 5003 and 8080 in the security group.
3. Build and start everything:
```
docker compose up --build
```
4. Open http://localhost:8080 (or http://YOUR-SERVER-IP:8080).
5. To check the APIs on their own:
```
curl http://localhost:5001/products
curl http://localhost:5002/cart
curl http://localhost:5003/orders
```
6. To stop:
```
docker compose down
```

## What I learned

- How to split one app into small services and let the browser call each one directly.
- How to write a Dockerfile for a Python app and for a static site, and how Compose starts them in the right order.
- How a Jenkins pipeline is written in a Jenkinsfile, and that each stage is just the same shell commands I was running by hand.
- What Trivy reports and why a HIGH or CRITICAL finding is the one that matters.
- Why the frontend needs the API address written into it, and why the page breaks when the server IP changes.
- That containers keep data only in memory here, so a restart empties the cart and the orders.

## Next steps

Kubernetes manifests for EKS and monitoring with Prometheus and Grafana are the next part of this project. They are not in this repo yet.
