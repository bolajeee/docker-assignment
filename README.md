# Love Calculator

A small Flask web app. Enter two names and it returns a score from 0 to 100. The same pair always gets the same score. Results are saved in a Postgres database, and the last 10 are shown on the page. It is a demo for learning Docker, so the score is just for fun.

Docker Hub: https://hub.docker.com/r/bolajeee1/love-calculator

## How to build and run

You need Docker with Docker Compose.

1. Clone the repository and open the folder:
   ```bash
   git clone https://github.com/bolajeee/docker-assignment.git
   cd docker-assignment
   ```
2. Create your settings file, then set your own password in it:
   ```bash
   cp .env.example .env
   ```
3. Build and start both containers:
   ```bash
   docker compose up -d --build
   ```
4. Open http://localhost:5000
5. Stop the app:
   ```bash
   docker compose down
   ```

## Services

Docker Compose defines two services in `compose.yaml`:

- **app**: the Flask application, built from the `Dockerfile`. Port 5000 is published so the browser can reach it.
- **db**: Postgres 17. It has no published port, because only the app needs to reach it.

The app waits for the database health check to pass before it starts.

## How the Docker volume works

The `db-data` volume is mounted at `/var/lib/postgresql/data`, where Postgres keeps its files. Compose adds the project folder name to the front of the volume name.

A container is disposable, but the volume lives outside it:

- `docker compose down` removes the containers and network. The volume and saved results remain.
- `docker compose up -d` starts new containers that use the same data.
- `docker compose down -v` also deletes the volume, so the results are lost.

## How the containers communicate

Compose creates a private network and connects both services to it. On that network, each service name works as a hostname, so the app connects to the database at `db` (set by `DB_HOST`). It cannot use `localhost`, because inside the app container that means the app container itself.

## What I learned

- An image is a template, a container is a running copy of it, and a volume keeps data after containers are removed.
- Copying `requirements.txt` and installing before copying the code lets Docker reuse the cached layer when only the code changes.
- Small mistakes in image names, tags or service names break a build or a connection, so read errors carefully.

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
