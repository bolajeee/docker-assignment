Docker Assignment Submission

Full Name: Ibrahim Omobolaji Ibrahim

GitHub Repository Link: https://github.com/bolajeee/docker-assignment

Docker Hub Repository Link: https://hub.docker.com/r/bolajeee1/love-calculator

Application Description:
A Love Calculator web app built with Python and Flask. A user enters two names and gets a score from 0 to 100. The same pair of names always gets the same score. Results are saved in a Postgres database, and the last 10 are shown on the page.

Docker Compose Status: Working. The app and database containers build and start with "docker compose up -d --build", the app waits for the database health check, and saved results remain after the containers are removed and recreated.

Screenshots: Included in the repository.

Brief Explanation:

1. How did you use Docker volumes?
I created a named volume called db-data and mounted it at /var/lib/postgresql/data, where Postgres stores its files. The data lives outside the container, so "docker compose down" followed by "docker compose up -d" keeps the saved results. Only "docker compose down -v" deletes them.

2. How did you configure Docker networking?
I used the default network that Docker Compose creates for the project. Both services join it and reach each other by service name, so the app connects to the database using the hostname "db". Only the app publishes a port (5000). The database has no published port, so it is not exposed to the host.

3. What services did you define in Docker Compose?
Two services. "app" is the Flask application, built from my Dockerfile. "db" is Postgres 17 (alpine), with a health check and the db-data volume.

4. What did you learn from this assignment?
An image is a template, a container is a running copy of it, and a volume keeps data after containers are removed. Copying requirements.txt and installing before copying the code lets Docker reuse the cached layer when only the code changes. Changing the code does not change a running container until the image is rebuilt. Pushing to Docker Hub also needs me to be logged in to the account that owns the image name.
