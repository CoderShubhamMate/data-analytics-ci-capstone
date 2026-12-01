# Data Analytics & CI/CD Capstone

![CI/CD Pipeline](https://github.com/CoderShubhamMate/data-analytics-ci-capstone/actions/workflows/ci.yml/badge.svg)

End-to-end **DataOps & Analytics Pipeline** that ingests live open-source data, cleans and transforms it with **Pandas**, queries KPIs in **SQLite**, exports **Excel & Matplotlib** reports, and serves metrics via a **Dockerized FastAPI** service.

## Architecture
\`Live CSV (tips.csv)\` ➔ \`Pandas Cleaning\` ➔ \`SQLite (GROUP BY + RANK)\` ➔ \`Excel + Chart Artifacts\` ➔ \`FastAPI + Docker\`

## Automated CI/CD Quality Gates
- **Linting**: \`flake8\`
- **Security**: \`bandit\` static vulnerability scan
- **Data & API Tests**: \`pytest\`
- **Container Smoke Test**: \`docker build\` + live \`curl -f /kpis\`
- **Artifacts**: Auto-uploads \`capstone_report.xlsx\` & \`daily_tips.png\`