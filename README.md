# Jenkins Pipeline Demo

A DevOps practice project: a declarative `Jenkinsfile` that tests a small Python app, builds a Docker image, runs the container and checks its health.

```
git push -> GitHub Actions -> temporary Jenkins -> Jenkinsfile
                                                   Test -> Docker Build -> Run -> Health Check
```

No Jenkins server is needed. GitHub Actions starts a temporary Jenkins in Docker, which is set up with Configuration as Code and runs the `Jenkinsfile`. The full Jenkins console output is in the Actions log.

| Path | Purpose |
|---|---|
| `Jenkinsfile` | The pipeline |
| `jenkins/` | Jenkins image and job configuration |
| `app.py`, `test_app.py` | App and tests |
| `.github/workflows/ci.yml` | Starts Jenkins and runs the pipeline |

This Jenkins has no login and uses the runner's Docker socket. That is only suitable for a temporary CI machine, not for a real server.
