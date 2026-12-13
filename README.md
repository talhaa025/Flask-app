# Assignment Submission Portal + Jenkins CI

Flask portal (name, registration number, title, URL) with validation, saved submissions, pytest tests,
and a Jenkins pipeline (Controller + Agent in Docker).

## Run locally
```
pip install -r requirements.txt
python app.py          # http://localhost:5000
pytest                 # run tests
python receiver.py     # report receiver on 0.0.0.0:5001 (run outside Docker)
```

## Jenkins setup (replace sp23-bcs-025 with your reg number, lowercase)
```
$R = "sp23-bcs-025"
docker network create "${R}-jenkins-network"
docker volume create "${R}-jenkins-home"
docker volume create "${R}-agent-workspace"
docker run -d --name "${R}-jenkins-controller" --network "${R}-jenkins-network" --cpus 2 --memory 2g -p 8080:8080 -p 50000:50000 -v "${R}-jenkins-home:/var/jenkins_home" jenkins/jenkins:lts-jdk17
docker build -t "${R}-agent-image" ./agent
docker run -d --name "${R}-jenkins-agent" --network "${R}-jenkins-network" --cpus 1 --memory 1g -v "${R}-agent-workspace:/home/jenkins/agent" -e JENKINS_URL="http://${R}-jenkins-controller:8080" -e JENKINS_AGENT_NAME="${R}-linux" -e JENKINS_SECRET="<secret>" -e JENKINS_WEB_SOCKET=true -e JENKINS_AGENT_WORKDIR=/home/jenkins/agent "${R}-agent-image"
```
Set Built-In Node executors to 0, create agent node `<reg>-linux` with the same label, create Pipeline job
`<reg>-assignment-pipeline` (Pipeline script from SCM, Poll SCM `H/2 * * * *`), start `receiver.py`, then build.

## Pipeline stages
Checkout, Environment Check, Install Dependencies, Test, Generate Report, Archive Artifacts, Send Report.
Failed tests mark the build FAILED but the report is still generated, archived and sent.
