Question 1: Jira Planning & Traceability

Jira Scrum setup: Organizes the capstone into a Hello DevOps Scrum project with a single Deploy Python hello app epic and linked stories/tasks covering Docker, Compose, Kubernetes, Ansible, and Jenkins, each scoped with descriptions, acceptance criteria, priorities, and story points.

Sprint & commit traceability: Tracks progress across To Do, In Progress, and Done on an active sprint board while referencing Jira issue keys (such as HD-2) in Git commit messages so every code and config change maps back to a planned deliverable.

Question 2: (Image vs. Container)

Add this under your Question 2 section in README.md:

Docker image: A read-only template containing the application code, runtime, libraries, and layered filesystem needed to start software.

Docker container: A runnable instance created from an image, adding a thin writable layer, isolated process/mount namespaces, and its own network state.

Question 3

Mutable tag behavior: latest is just a moving pointer to whatever image was last tagged as latest, not a guarantee of a specific release or API contract.

Drift & reproducibility: Two hosts or autoscaling events pulling latest at different times can end up running different OS packages or library versions, making bugs hard to reproduce.

Rollback risk: Without an explicit version tag or @sha256: digest, you cannot reliably tell which exact build was previously live or roll back cleanly.

Question 4:

Layer caching & non-root /data: 

Copying requirements.txt and installing dependencies before copying app.py caches the dependency layer across code changes, while running as a non-root user with /data owned by that user keeps execution safer without breaking visits.txt writes.

Docker Hub link:

https://hub.docker.com/repository/docker/sasiprakash1729/hello-app/general