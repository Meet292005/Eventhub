#!/usr/bin/env bash
# Exit on error
set -o errexit

# Install required dependencies
pip install --upgrade pip
pip install -r requirements.txt

# Collect static files for WhiteNoise
python manage.py collectstatic --noinput

# Run database migrations
python manage.py migrate
