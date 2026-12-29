# InfraGuard – Docker-Based Multi-Service Application

## 1. Project Overview

InfraGuard is a beginner-friendly containerized application built using Python, Flask, Docker, and Docker Compose.

It contains two independent services:

- **Quotes API:** Provides random motivational quotes.
- **Web Application:** Displays quotes through a simple web interface.

Both services run in separate Docker containers and communicate through a Docker network.

## 2. Project Architecture

```text
                 User / Browser
                       |
                       v
               Web Application
                (Port 8080)
                       |
                       v
                  Quotes API
                (Port 5000)
```

## 3. Technologies Used

- Python
- Flask
- Requests
- HTML, CSS and JavaScript
- Docker
- Docker Compose
- Git and GitHub

## 4. Project Structure

```text
InfraGuard/
├── compose.yaml
├── README.md
├── .gitignore
├── quotes-api/
│   ├── app.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .dockerignore
└── web/
    ├── app.py
    ├── requirements.txt
    ├── Dockerfile
    ├── .dockerignore
    └── templates/
        └── index.html
```

## 5. Application Features

### Quotes API
- Provides random motivational quotes.
- Includes a health-check endpoint.
- Runs independently in its own container.

### Web Application
- Displays motivational quotes.
- Allows users to request another quote.
- Communicates with the Quotes API through the backend.
- Uses an environment variable to configure the API URL.

### Docker Configuration
- Separate Dockerfiles for both services.
- Docker Compose manages both containers.
- Automatic container health checks.
- Web service waits for the API to become healthy.

## 6. Running the Project

### Prerequisites
- Docker Desktop
- Docker Compose

### Start the application

```bash
docker compose up -d --build
```

### Check container status

```bash
docker compose ps
```

### Access the application

Web Application:

http://localhost:8080

Quotes API:

http://localhost:5000/quote

API Health Check:

http://localhost:5000/health

### View logs

```bash
docker compose logs
```

### Stop containers

```bash
docker compose stop
```

### Stop and remove containers and network

```bash
docker compose down
```

## 7. Health Checks

Both services have Docker health checks configured.

- Quotes API health check: `/health`
- Web application health check: `/`

Docker reports whether each container is healthy.

## 8. Learning Outcomes

Through this project, I learned:

- How to create and run Docker containers.
- How to write Dockerfiles.
- How to build Docker images.
- How Docker networking works.
- How containers communicate with each other.
- How to use Docker Compose.
- How to configure environment variables.
- How to implement container health checks.
- How to manage project versions using Git and GitHub.

## 9. Future Improvements

- Add persistent database storage.
- Implement structured application logging.
- Add monitoring and resource tracking.
- Use a production-ready WSGI server.
- Introduce automated testing and CI/CD.

## 10. Repository

GitHub: https://github.com/dwarekar10nov-ddq/InfraGuard.git
