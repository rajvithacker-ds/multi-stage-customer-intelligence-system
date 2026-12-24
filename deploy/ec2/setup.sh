#!/usr/bin/env bash
# Run on a fresh Ubuntu 24.04 EC2 instance, from the project root.
set -euo pipefail

sudo apt-get update
sudo apt-get install -y python3-venv
python3 -m venv .venv
.venv/bin/pip install -r api/requirements.txt

for name in customer-api customer-dashboard; do
  sed -e "s|__DIR__|$(pwd)|g" -e "s|__USER__|$(whoami)|g" "deploy/ec2/$name.service" \
    | sudo tee "/etc/systemd/system/$name.service" >/dev/null
done
sudo systemctl daemon-reload
sudo systemctl enable --now customer-api customer-dashboard
