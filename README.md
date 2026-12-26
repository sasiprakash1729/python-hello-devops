# DevOps Capstone Project: Python Hello App

## Question 1: Jira
* **Jira Scrum setup:** Organizes the capstone into a **Hello DevOps** Scrum project with a single **Deploy Python hello app** epic and linked stories/tasks covering Docker, Compose, Kubernetes, Ansible, and Jenkins, each scoped with descriptions, acceptance criteria, priorities, and story points.
* **Sprint & commit traceability:** Tracks progress across To Do, In Progress, and Done on an active sprint board while referencing Jira issue keys (such as `HD-2`) in Git commit messages so every code and config change maps back to a planned deliverable.
* **Screenshots:** `screenshots/q1-backlog.png`, `screenshots/q1-board-start.png`, `screenshots/q1-board-end.png`.

## Question 2: Docker Basics
* **Docker image:** A read-only template containing the application code, runtime, libraries, and layered filesystem needed to start software.
* **Docker container:** A runnable instance created from an image, adding a thin writable layer, isolated process/mount namespaces, and its own network state.
* **Screenshots:** `screenshots/q2-running-page.png`, `screenshots/q2-docker-ps.png`.

## Question 3: Docker Pull
* **Mutable tag behavior:** `latest` is just a moving pointer to whatever image was last tagged as `latest`, not a guarantee of a specific release or API contract.
* **Drift & reproducibility:** Two hosts or autoscaling events pulling `latest` at different times can end up running different OS packages or library versions, making bugs hard to reproduce.
* **Rollback risk:** Without an explicit version tag or `@sha256:` digest, you cannot reliably tell which exact build was previously live or roll back cleanly.
* **Screenshots:** `screenshots/q3-images-sizes.png`, `screenshots/q3-digest-pull.png`.

## Question 4: Docker Image
* **Layer caching & non-root `/data`:** Copying `requirements.txt` and installing dependencies before copying `app.py` caches the dependency layer across code changes, while running as a non-root user with `/data` owned by that user keeps execution safer without breaking `visits.txt` writes.
* **Docker Hub link:** `https://hub.docker.com/repository/docker/sasiprakash1729/hello-app/general`
* **Screenshots:** `screenshots/q4-build-v1.png`, `screenshots/q4-build-v2-cache.png`, `screenshots/q4-history.png`, `screenshots/q4-dockerhub.png`.

## Question 5: Docker Volume

**Objective:** Persist the Flask visit counter across container replacements using a named volume, verify live host edits via a bind mount, and compare both storage mechanisms.

### Commands
```powershell
# 1. Create named volume and inspect it
docker volume create hello-data
docker volume inspect hello-data

# 2. Run app with named volume mounted at /data and call 5 times
docker run -d --name hello-vol -p 5000:5000 -v hello-data:/data hello-app:v2
1..5 | ForEach-Object { curl.exe http://localhost:5000 }

# 3. Remove container, start a new one with the same volume, verify count continues (6)
docker rm -f hello-vol
docker run -d --name hello-vol-2 -p 5000:5000 -v hello-data:/data hello-app:v2
curl.exe http://localhost:5000

# 4. Bind mount project folder into python:3.12-slim and verify live host edits
"initial host note" | Out-File -Encoding utf8 bind-test.txt
docker run --rm -v "${PWD}:/workspace" python:3.12-slim cat /workspace/bind-test.txt
"updated on host" | Add-Content -Encoding utf8 bind-test.txt
docker run --rm -v "${PWD}:/workspace" python:3.12-slim cat /workspace/bind-test.txt

# Cleanup temporary container & test file
docker rm -f hello-vol-2
Remove-Item bind-test.txt -ErrorAction SilentlyContinue

## Question 6: Docker Network

```powershell
docker network create hello-net
docker run -d --name web1 --network hello-net hello-app:v2
docker run -d --name web2 --network hello-net hello-app:v2
docker exec web2 python -c "import urllib.request; print(urllib.request.urlopen('http://web1:5000').read().decode())"
docker network inspect hello-net
docker rm -f web1 web2
docker run -d --name web1-def hello-app:v2
docker run -d --name web2-def hello-app:v2
docker exec web2-def python -c "import urllib.request; print(urllib.request.urlopen('http://web1-def:5000').read().decode())"
docker rm -f web1-def web2-def

## Question 7: Docker Compose
* **Config files:** `docker-compose.yml` and `.env` (`GREETING=Hello from Docker Compose`).
* **Commands:**
  ```powershell
  docker compose up -d --build
  docker compose ps
  docker compose logs --tail=20
  curl.exe http://localhost:5000
  curl.exe http://localhost:5003
  docker compose down


  ## Question 8: Kubernetes on minikube
* **Commands:**
  ```powershell
  minikube start --driver=docker
  kubectl cluster-info
  kubectl get nodes
  kubectl get pods -n kube-system
  kubectl create namespace capstone
  kubectl config set-context --current --namespace=capstone
  minikube image load hello-app:v2

  ## Question 9: Kubernetes Containers
* **Manifests:** `k8s/deployment.yaml` (2 replicas, `IfNotPresent`, CPU/memory requests & limits, `/` readiness/liveness probes) and `k8s/service.yaml` (`NodePort` on `30080`).
* **Probe side effect:** Both readiness and liveness probes hit `/`, so each probe execution increments the visit counter in `visits.txt`.
* **Commands:**
  ```bash
  kubectl apply -f k8s/deployment.yaml -f k8s/service.yaml
  kubectl get pods -n capstone
  minikube service hello-service -n capstone --url
  kubectl scale deployment hello-app --replicas=4 -n capstone
  kubectl delete pod <pod-name> -n capstone
  kubectl set image deployment/hello-app hello-app=hello-app:v3 -n capstone
  kubectl rollout status deployment/hello-app -n capstone
  kubectl rollout history deployment/hello-app -n capstone
  kubectl rollout undo deployment/hello-app -n capstone

  ## Question 10: Kubernetes Volume
* **Manifests:** `k8s/pvc.yaml` (1 Gi `ReadWriteOnce`), `k8s/configmap.yaml` (mounted read-only at `/config`), and `k8s/deployment.yaml` (1 replica, `fsGroup: 1000`, PVC mounted at `/data`).
* **Commands:**
  ```bash
  kubectl apply -f k8s/pvc.yaml -f k8s/configmap.yaml -f k8s/deployment.yaml
  kubectl get pv,pvc -n capstone
  URL=$(minikube service hello-service -n capstone --url)
  curl -s "$URL"
  kubectl delete pod -l app=hello-app -n capstone
  kubectl wait --for=condition=ready pod -l app=hello-app -n capstone --timeout=90s
  curl -s "$URL"
  kubectl exec -n capstone deploy/hello-app -- cat /config/app-note.txt

  ## Question 11: Ansible Playbook
* **Files:** `ansible/inventory.ini` (local connection to `localhost`) and `ansible/deploy.yml` (parameterized `image_name`, `image_tag`, `host_port` set to `5002`, directory creation, file copy, image build, container run, and `uri` HTTP 200 check with retries).
* **Commands:**
  ```bash
  ansible-playbook -i ansible/inventory.ini ansible/deploy.yml
  ansible-playbook -i ansible/inventory.ini ansible/deploy.yml
  curl -i [http://127.0.0.1:5002/](http://127.0.0.1:5002/)

  ## Question 12: Jenkins Pipeline
* **Files:** `test_app.py` (uses `tmp_path` and `monkeypatch` for `DATA_DIR` isolation) and `Jenkinsfile` (`Checkout`, `Setup`, `Test`, `Deploy`, `Verify` stages; runs directly on the Jenkins host on port `5001` with `JENKINS_NODE_COOKIE=dontKillMe` and archives `app.py`, `requirements.txt`, and `version.txt`).
* **Screenshots:** `screenshots/q12-stage-view.png`, `screenshots/q12-console-log.png`, `screenshots/q12-app-response.png`.
* **Verification:** Triggered a second build after updating the default `GREETING` in `app.py` and confirmed the new message from `http://127.0.0.1:5001/`.