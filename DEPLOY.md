# Deployment notes

This project is containerized with Docker Compose. Steps to deploy to a server or CI/CD pipeline:

1. Build images locally or in CI:

   - Backend: `docker build -t <registry>/dashboard-backend:TAG ./backend`
   - Frontend: `docker build -t <registry>/dashboard-frontend:TAG ./frontend`

2. Push images to a registry:

   - `docker push <registry>/dashboard-backend:TAG`
   - `docker push <registry>/dashboard-frontend:TAG`

3. Update `docker-compose.yml` to reference the pushed images (replace build: with image:).

4. Provide environment variables for production (use `.env` and secrets manager for credentials). Ensure MongoDB is production-ready (authentication, storage, backups).

5. On the target host, run:

   ```bash
   docker-compose pull
   docker-compose up -d
   ```

Notes / tips:
- Use a managed MongoDB (Atlas) or provision a VM with persistent volumes.
- Replace `host.docker.internal` usage in tests with the actual host/ingress hostname when deploying.
- Optionally add a reverse proxy (nginx / Traefik) for TLS and routing.
