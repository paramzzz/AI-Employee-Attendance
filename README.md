# AI-Based Employee Attendance and Workforce Analytics System

A simple Flask + MySQL employee attendance application prepared for the Git & Docker technical assignment.

## Run with Docker

```bash
docker compose up --build
```

Open:

http://localhost:5000

## Stop

```bash
docker compose down
```

## Git workflow example

```bash
git init
git add .
git commit -m "Initial project structure"
git branch -M main
git checkout -b development
git checkout -b feature/attendance
git add .
git commit -m "Add attendance management module"
git checkout development
git merge feature/attendance
```
Feature branch update for attendance module.
