# Ping-pong

Simple Flask web server that responds to `GET /pingpong` with `pong <n>`
and increases the counter by one with every request.
The counter is kept in memory, so it resets when the pod restarts.

Environment variables:
- `PORT`: port to listen on (default 3000)

## Build

```bash
cd ping_pong
docker build -t juju3333/ping-pong:1.9 .
```

## Run locally

```bash
docker run --rm -p 3000:3000 juju3333/ping-pong:1.9
curl localhost:3000/pingpong
```

## Run in Kubernetes (k3d)

The app shares the Ingress of the Log output application, which routes
`/pingpong` to this app. The cluster needs host port 8081 mapped to port 80 (Traefik):

```bash
k3d cluster create -p 8081:80@loadbalancer --agents 2
```

Deploy:

```bash
k3d image import juju3333/ping-pong:1.9 -c k3s-default
kubectl apply -f manifests/
kubectl apply -f ../log_output/manifests/ingress.yaml
```

Then open http://localhost:8081/pingpong

Request path: `localhost:8081/pingpong` → Traefik (port 80) → Ingress `log-output-ingress`
→ Service `ping-pong-svc` (ClusterIP) → container port `3000`.
