# Job Aggregator API

A backend project built with **FastAPI**, **PostgreSQL**, and **JWT authentication** that aggregates job listings from an external API and allows users to search, filter, and save jobs.

---

## Features

* User registration
* JWT authentication
* Search jobs from external API
* Filter jobs by keyword and location
* Pagination support
* Save jobs
* View saved jobs
* Remove saved jobs
* PostgreSQL database integration

---

## Tech Stack

* Python
* FastAPI
* PostgreSQL
* SQLAlchemy
* JWT Authentication
* Requests library

---

## Project Structure

```
job_aggregator_api
│
├── app
│   ├── main.py
│   ├── core
│   ├── database
│   ├── models
│   ├── schemas
│   ├── api
│   ├── services
│   └── utils
│
├── .env
├── requirements.txt
└── README.md
```

---

## Installation
Create virtual environment

```
python -m venv venv
```

Activate environment

Windows

```
venv\Scripts\activate
```

Install dependencies

```
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the root directory

```
DATABASE_URL=postgresql://username:password@localhost:5432/job_db
SECRET_KEY=your_secret_key
ALGORITHM=HS256

ADZUNA_APP_ID=your_app_id
ADZUNA_APP_KEY=your_app_key
```

---

## Run Server

```
uvicorn app.main:app --reload
```

API docs available at

```
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### Authentication

```
POST /auth/login
```

### Users

```
POST /users
```

### Jobs

```
GET /jobs
```

### Save Job

```
POST /jobs/save
```

### Saved Jobs

```
GET /jobs/saved
```

### Delete Saved Job

```
DELETE /jobs/saved/{job_id}
```

---

## Example Job Search

```
GET /jobs?keyword=python&location=delhi&page=1
```

---

## Author

Backend project created for learning and backend development practice.
