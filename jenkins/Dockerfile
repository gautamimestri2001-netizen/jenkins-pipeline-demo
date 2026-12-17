# Jenkins with the tools and plugins the pipeline needs
FROM jenkins/jenkins:lts-jdk21
USER root
RUN apt-get update && apt-get install -y --no-install-recommends python3 curl
COPY --from=docker:cli /usr/local/bin/docker /usr/local/bin/docker
RUN jenkins-plugin-cli --plugins workflow-aggregator git configuration-as-code job-dsl
