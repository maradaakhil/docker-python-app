# Dockerized Python Web Application

## Project Description
A simple Python Flask web application packaged and deployed using Docker.

## Technologies Used
- Python
- Flask
- Docker
- Ubuntu Linux

## Features
- Home page
- Health-check endpoint
- About endpoint
- Docker containerization
- Portable application deployment

## Project Structure
```text
docker-python-app/
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
└── README.md
```

## Run Locally
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

## Build Docker Image
```bash
docker build -t my-python-app .
```

## Run Docker Container
```bash
docker run -d -p 5000:5000 --name flask-container my-python-app
```

## Access Application
- http://localhost:5000
- http://localhost:5000/health
- http://localhost:5000/about
