#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt
python helpdesk/manage.py collectstatic --no-input
