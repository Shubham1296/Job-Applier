# Job Application Automation

This project contains Python scripts to automate job applications on LinkedIn and Naukri. It also includes a full-stack application called `applyEasy` to manage and track job applications.

## Features

- **LinkedIn Job Application:** A script to automatically apply for "Easy Apply" jobs on LinkedIn.
- **Naukri Job Application:** A script to search for specific jobs on Naukri and apply to them. It uses an AI-powered API to answer chatbot questions during the application process.
- **applyEasy Application:** A web application to keep track of the jobs you've applied to. It has a FastAPI backend and a simple HTML frontend.

## How to run the scripts

### Prerequisites

- Python 3
- Playwright

Install the required packages:

```bash
pip install playwright
playwright install
```

### LinkedIn Job Application

The `linkdin_apply.py` script automates the process of applying for "Easy Apply" jobs on LinkedIn.

**Usage:**

1.  Open the `linkdin_apply.py` file and replace the placeholder credentials with your LinkedIn username and password.
2.  Run the script:

```bash
python linkdin_apply.py
```

### Naukri Job Application

The `naukri_job_specefic.py` script searches for jobs on Naukri, applies to them, and uses an AI to answer any questions asked by the chatbot.

**Usage:**

1.  Open the `naukri_job_specefic.py` file and replace the placeholder credentials with your Naukri username and password.
2.  Run the script:

```bash
python naukri_job_specefic.py
```

## The `applyEasy` Application

The `applyEasy` application is a web-based tool to manage your job applications.

### Backend

The backend is a FastAPI application that provides APIs to manage job applications.

### Frontend

The frontend is a simple HTML page that interacts with the backend to display the applied jobs.

### How to run the application using Docker

The easiest way to run the `applyEasy` application is by using Docker.

**Prerequisites:**

- Docker
- Docker Compose

**Usage:**

1.  Navigate to the `applyEasy` directory:

```bash
cd applyEasy
```

2.  Create a `.env` file and add your Naukri credentials:

```
NAUKRI_USERNAME="your-naukri-username"
NAUKRI_PASSWORD="your-naukri-password"
```

3.  Run the application using Docker Compose:

```bash
docker-compose up -d
```

The application will be available at `http://localhost:8080`.
