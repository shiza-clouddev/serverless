
# Serverless Local Lab (Knative + FastAPI)

## A) Run locally (no Kubernetes)
```
cd app
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8080
```
Open `index.html` and set backend URL to `http://127.0.0.1:8080`.

## B) Knative Quickstart path (fastest to scale-to-zero)
1. Install kn CLI + quickstart (see Knative docs).
2. kn quickstart kind
3. Build local image:
```
cd app
docker build -t dev.local/hello-kn:latest .
```
4. (Ensure skipping tag resolving for dev.local)
```
kubectl patch configmap config-deployment -n knative-serving --type=merge   -p '{"data":{"registries-skipping-tag-resolving":"dev.local,ko.local"}}'
```
5. Deploy:
```
kn service create hello-kn --image dev.local/hello-kn:latest --port 8080
kn service describe hello-kn -o url
```
6. Browse to the URL or use curl to trigger (first hit will cold-start).

## C) Manual apply (if you already have Serving + Kourier)
```
docker build -t dev.local/hello-kn:latest ./app
kubectl apply -f knative-service.yaml
```
Then set domain to `127.0.0.1.nip.io` and forward Kourier or use your ingress URL.
