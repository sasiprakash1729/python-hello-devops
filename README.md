Question 1: Jira Planning & Traceability

Jira Scrum setup: Organizes the capstone into a Hello DevOps Scrum project with a single Deploy Python hello app epic and linked stories/tasks covering Docker, Compose, Kubernetes, Ansible, and Jenkins, each scoped with descriptions, acceptance criteria, priorities, and story points.

Sprint & commit traceability: Tracks progress across To Do, In Progress, and Done on an active sprint board while referencing Jira issue keys (such as HD-2) in Git commit messages so every code and config change maps back to a planned deliverable.

Question 2: (Image vs. Container)

Add this under your Question 2 section in README.md:

Docker image: A read-only template containing the application code, runtime, libraries, and layered filesystem needed to start software.

Docker container: A runnable instance created from an image, adding a thin writable layer, isolated process/mount namespaces, and its own network state.
