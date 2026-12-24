# AWS EC2 deployment

## What was deployed

During the project, Ninad Joshi deployed the FastAPI REST API and the Streamlit dashboard on AWS EC2 (July 2026):

- Instance: t3.micro, Ubuntu 24.04, Asia Pacific (Mumbai)
- Open ports: 22 (SSH), 80, 8000 (API), 8501 (dashboard)

The AWS free plan has since expired, so the instance is no longer running and there is no live API link.

## Screenshots from the deployment

Account IDs, IP addresses and resource IDs are covered.

**API documentation (Swagger UI)**

![FastAPI Swagger UI](../../docs/screenshots/api-swagger.png)

**EC2 instance**

![EC2 instance summary](../../docs/screenshots/ec2-instance.png)

**SSH session**

![Ubuntu SSH terminal](../../docs/screenshots/ec2-ssh.png)

**Inbound rules**

![Security group inbound rules](../../docs/screenshots/ec2-security-group.png)

## About these files

The original deployment files are not in this repository. `api/main.py` and the files in this folder were recreated from the project report so the app can be run and deployed again.

## Deploy again

1. Launch an Ubuntu 24.04 EC2 instance.
2. In its security group, allow ports 22, 8000 and 8501 from your own IP only. The API has no authentication.
3. Connect over SSH, then:

```bash
git clone https://github.com/rajvithacker-ds/multi-stage-customer-intelligence-system.git
cd multi-stage-customer-intelligence-system
bash deploy/ec2/setup.sh
```

4. API docs are at `http://YOUR-INSTANCE-IP:8000/docs` and the dashboard is at `http://YOUR-INSTANCE-IP:8501`.

Stop or terminate the instance when you finish, to avoid charges.
