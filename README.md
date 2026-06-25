# CICIoMT2024 Dataset Sync Agent

An automation tool that downloads the CICIoMT2024 WiFi & MQTT training CSV datasets and synchronizes them with Google Drive.

## Features

- Browser automation using Playwright
- Google Drive API integration
- Automatic upload
- Deletes local copies after upload
- Resume support (skips already uploaded files)
- Session persistence

## Tech Stack

- Python
- Playwright
- Google Drive API
- PyDrive2

## Workflow

CICIoMT2024 Website
        ↓
Playwright Browser
        ↓
Download CSV
        ↓
Google Drive
        ↓
Delete Local Copy

## Installation

pip install -r requirements.txt

## Configuration

1. Create Google OAuth credentials.
2. Save as client_secrets.json.
3. Run save_session.py.
4. Run sync_ciciomt.py.
