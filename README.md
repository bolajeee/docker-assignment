# Love Calculator

TODO: what the app does, in 1-2 sentences.

Docker Hub: https://hub.docker.com/r/bolajeee1/love-calculator

## How to run with Docker Compose

1. Clone this repository and open the folder.
2. Create your settings file, then set a password in it:
   `cp .env.example .env`
3. Start: `docker compose up -d --build`
4. Open: TODO
5. Stop: `docker compose down`

## Services

TODO: name the two services and what each does.

## How the Docker volume works

TODO: volume name, what it stores, what survives `down`,
and what `down -v` does.

## How the containers communicate

TODO: the network Compose created, and the name the app
uses to reach the database.

## What I learned

TODO: 2-3 things.

## Screenshots

### Build and image
![Application build](screenshots/app-build.png)

![Docker images](screenshots/docker-images.png)

![Docker Hub repository](screenshots/dockerhub-repository.png)

### Compose, volume and network
![Running services](screenshots/docker-compose.png)

![Docker volume](screenshots/docker-volumes.png)

![Docker network](screenshots/docker-network.png)

### The app
![App running](screenshots/app-browser.png)

![Data kept after restart](screenshots/data-persisted.png)
