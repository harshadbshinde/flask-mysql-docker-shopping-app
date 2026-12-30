# Flask + MySQL Shopping Application | Docker & GitHub Actions CI/CD

## Project Overview

This project is a Flask-based Shopping Application integrated with a MySQL database. Both Flask and MySQL are containerized using Docker.

GitHub Actions is used to automate the CI/CD pipeline, which builds both Docker images and pushes them to Docker Hub whenever changes are pushed to the `main` branch.

The Flask and MySQL containers communicate with each other through a custom Docker network.

## Project Architecture

```text
                  Developer
                      |
                      v
                GitHub Repository
                      |
                      v
              GitHub Actions CI/CD
                      |
              +-------+-------+
              |               |
              v               v
         Build Flask      Build MySQL
         Docker Image     Docker Image
              |               |
              v               v
          Docker Hub      Docker Hub
              |               |
              +-------+-------+
                      |
                      v
                Docker Network
                  my-network
                      |
             +--------+--------+
             |                 |
             v                 v
        Flask Container   MySQL Container
          Port 5000         Port 3306
             |                 |
             +-----------------+
              Database Communication
```

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Flask | Web application framework |
| MySQL | Relational database |
| Docker | Containerization |
| Docker Network | Container communication |
| Docker Hub | Docker image repository |
| Git | Version control |
| GitHub | Source code management |
| GitHub Actions | CI/CD automation |

## Project Structure

```text
flask-mysql-docker-shopping-app/
│
├── Flask-app/
│   ├── Dockerfile
│   ├── app.py
│   ├── requirements.txt
│   ├── static/
│   └── templates/
│
├── mysql-db/
│   ├── Dockerfile
│   └── init.sql
│
└── .github/
    └── workflows/
        └── docker.yml
```

## Docker Images

Two separate Docker images are created and pushed to Docker Hub.

| Application | Docker Hub Image |
|---|---|
| Flask | `harshadbshinde/shopping-flask:latest` |
| MySQL | `harshadbshinde/shopping-mysql:latest` |

### Docker Hub Repositories

- [Flask Docker Image](https://hub.docker.com/r/harshadbshinde/shopping-flask)
- [MySQL Docker Image](https://hub.docker.com/r/harshadbshinde/shopping-mysql)

## Docker Networking

A custom Docker bridge network named `my-network` is used to connect the Flask and MySQL containers.

### Network Configuration

| Container | Container Name | Port |
|---|---|---|
| Flask | flask-container | 5000 |
| MySQL | mysql-db | 3306 |

Flask connects to MySQL using the container name as the database hostname.

```text
DB_HOST=mysql-db
DB_PORT=3306
```

Both containers must be attached to the same Docker network.

## GitHub Actions CI/CD Pipeline

GitHub Actions automates the Docker image build and push process.

### Pipeline Workflow

1. Developer pushes code to the GitHub repository.
2. GitHub Actions workflow is triggered automatically.
3. Checkout the source code.
4. Set up Docker Buildx.
5. Authenticate with Docker Hub.
6. Build the Flask Docker image.
7. Push the Flask image to Docker Hub.
8. Build the MySQL Docker image.
9. Push the MySQL image to Docker Hub.

Both images are pushed with the `latest` tag and Git commit SHA tag.

### GitHub Repository Secrets

Configure the following secrets:

**GitHub Repository → Settings → Secrets and variables → Actions**

| Secret Name | Description |
|---|---|
| `DOCKER_USERNAME` | Docker Hub username |
| `DOCKER_PASSWORD` | Docker Hub access token |

## Docker Setup and Execution

### 1. Clone the Repository

```bash
git clone https://github.com/harshadbshinde/flask-mysql-docker-shopping-app.git

cd flask-mysql-docker-shopping-app
```

### 2. Build Flask Docker Image

```bash
docker build -t shopping-flask ./Flask-app
```

### 3. Build MySQL Docker Image

```bash
docker build -t shopping-mysql ./mysql-db
```

### 4. Create Docker Network

```bash
docker network create my-network
```

### 5. Create Docker Volume

```bash
docker volume create shopping-data
```

### 6. Run MySQL Container

```bash
docker run -d \
  --name mysql-db \
  --network my-network \
  -v shopping-data:/var/lib/mysql \
  -e MYSQL_ROOT_PASSWORD=your-root-password \
  -e MYSQL_DATABASE=shopping_db \
  -e MYSQL_USER=harshad \
  -e MYSQL_PASSWORD=your-db-password \
  shopping-mysql
```

### 7. Run Flask Container

```bash
docker run -d \
  --name flask-container \
  --network my-network \
  -p 5000:5000 \
  -e DB_HOST=mysql-db \
  -e DB_USER=harshad \
  -e DB_PASSWORD=your-db-password \
  -e DB_NAME=shopping_db \
  shopping-flask
```

### 8. Access the Application

Open the application in your browser:

```text
http://localhost:5000
```

## Pull Images from Docker Hub

You can also pull the published images directly from Docker Hub.

### Pull Flask Image

```bash
docker pull harshadbshinde/shopping-flask:latest
```

### Pull MySQL Image

```bash
docker pull harshadbshinde/shopping-mysql:latest
```

After pulling both images, create the Docker network and run the containers using the commands provided above, replacing the local image names with the Docker Hub image names.

## Verify Docker Containers

Check running containers:

```bash
docker ps
```

Check Docker network:

```bash
docker network inspect my-network
```

Check Flask logs:

```bash
docker logs flask-container
```

Check MySQL logs:

```bash
docker logs mysql-db
```

## Key Features

- Flask-based shopping application.
- MySQL database integration.
- Separate Docker images for Flask and MySQL.
- Custom Docker bridge network for container communication.
- Docker volume for persistent MySQL data.
- Automated Docker image builds using GitHub Actions.
- Automatic Docker Hub image publishing.
- Git commit SHA and latest image tagging.

## Learning Outcomes

Through this project, I practiced:

- Containerizing Flask and MySQL applications using Docker.
- Creating and managing custom Docker networks.
- Establishing communication between multiple containers.
- Managing persistent database storage using Docker volumes.
- Writing Dockerfiles for different application components.
- Automating Docker builds and pushes using GitHub Actions.
- Managing Docker images using Docker Hub.
- Implementing a basic CI/CD pipeline.

## Author

**Harshad Shinde**

GitHub: [harshadbshinde](https://github.com/harshadbshinde)

Project Repository: [flask-mysql-docker-shopping-app](https://github.com/harshadbshinde/flask-mysql-docker-shopping-app.git)

---

**Project Technologies:** Flask | MySQL | Docker | Docker Hub | GitHub Actions
