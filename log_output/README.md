# Log output

Two containers in one pod, sharing an emptyDir volume mounted at `/usr/src/app/files`:

- **writer**: generates a random string on startup and appends a line
  `<timestamp>: <random string>` to `/usr/src/app/files/log.txt` every 5 seconds.
- **reader**: serves the content of that file over HTTP on `/` (port 3000).

Environment variables:
- `LOG_FILE`: path of the shared file (both containers, default `/usr/src/app/files/log.txt`)
- `PORT`: port the reader listens on (default 3000)

## Build

```bash
cd log_output
docker build -t juju3333/log-output-writer:1.10 writer
docker build -t juju3333/log-output-reader:1.10 reader
```

## Run locally

Both containers share a Docker volume, the local equivalent of the emptyDir:

```bash
docker volume create logtest
docker run -d --name writer -v logtest:/usr/src/app/files juju3333/log-output-writer:1.10
docker run --rm -p 3000:3000 -v logtest:/usr/src/app/files juju3333/log-output-reader:1.10
curl localhost:3000
```

Clean up: `docker rm -f writer && docker volume rm logtest`

## Run in Kubernetes (k3d)

The cluster needs host port 8081 mapped to port 80 (Traefik):

```bash
k3d cluster create -p 8081:80@loadbalancer --agents 2
```

For an existing cluster: `k3d cluster edit k3s-default --port-add "8081:80@loadbalancer"`.

Deploy:

```bash
k3d image import juju3333/log-output-writer:1.10 juju3333/log-output-reader:1.10
kubectl apply -f manifests/
kubectl logs deployment/log-output -c writer
kubectl logs deployment/log-output -c reader
```

Then open http://localhost:8081

The Ingress `log-output-ingress` is shared with the ping-pong application:

- `localhost:8081/` → `log-output-svc:2345` → reader container port `3000`
- `localhost:8081/pingpong` → `ping-pong-svc:2346` → ping-pong container port `3000`
