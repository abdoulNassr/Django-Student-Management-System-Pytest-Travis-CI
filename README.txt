# Student Management System

## Overview

The **Student Management System** is a web application developed using Django and Django REST Framework. It provides an interface for managing student information and performing CRUD (Create, Read, Update, Delete) operations.

The application also provides a REST API for interacting with student records and includes automated testing with Pytest and Continuous Integration using Travis CI.

## Features

- Add new student records.
- View a list of registered students.
- Update existing student information.
- Delete student records.
- Assign student grades and majors.
- Validate student information, including names, ages, addresses, and majors.
- Generate a unique identifier for each student.
- Access student information through a REST API.
- Automated testing using Pytest.
- Continuous Integration with Travis CI.

## Technologies Used

- Python
- Django 5.1
- SQLite3
- Django REST Framework
- Pytest
- pytest-django
- Travis CI

## Project Structure

```text
Django-Student-Management-System/
│
├── .gitignore
├── .travis.yml
├── pytest.ini
├── README.md
├── requirements.txt
│
└── StudentSystem/
    ├── manage.py
    ├── db.sqlite3
    │
    ├── StudentSystem/
    │   ├── settings.py
    │   ├── urls.py
    │   ├── asgi.py
    │   └── wsgi.py
    │
    └── student/
        ├── admin.py
        ├── apps.py
        ├── forms.py
        ├── models.py
        ├── serializers.py
        ├── tests.py
        ├── urls.py
        ├── views.py
        ├── migrations/
        ├── static/
        └── templates/
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Django-Student-Management-System.git
```

Navigate into the project directory:

```bash
cd Django-Student-Management-System
```

### 2. Create a virtual environment

```bash
python -m venv StudentSystem_env
```

Activate the environment.

**Linux/macOS:**

```bash
source StudentSystem_env/bin/activate
```

**Windows:**

```bash
StudentSystem_env\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply database migrations

```bash
cd StudentSystem
python manage.py migrate
```

### 5. Create an administrator account

```bash
python manage.py createsuperuser
```

Follow the prompts to configure your administrator username and password.

### 6. Start the development server

```bash
python manage.py runserver
```

Open your browser:

http://127.0.0.1:8000/

## Running Automated Tests with Pytest

This project uses **Pytest** and **pytest-django** to automate application testing.

The test suite covers:

- Student model creation and validation.
- Student form validation.
- Student CRUD operations.
- Django views and URL responses.
- REST API endpoints.

### Run all tests

From the repository root:

```bash
pytest
```

### Run tests with detailed output

```bash
pytest -v
```

### Run specific test categories

```bash
pytest -k Model
```

```bash
pytest -k Views
```

```bash
pytest -k API
```

Pytest-Django automatically creates a separate test database to execute the tests.

## Continuous Integration with Travis CI

This project uses **Travis CI** to automate the execution of tests whenever changes are pushed to the GitHub repository.

The CI pipeline performs the following operations:

1. Checks out the GitHub repository.
2. Sets up the Python environment.
3. Installs project dependencies.
4. Executes automated tests using Pytest.
5. Reports whether the build passes or fails.

### Travis CI Configuration

The `.travis.yml` file defines the CI environment and test execution:

```yaml
language: python

python:
  - "3.11"
  - "3.12"

install:
  - pip install -r requirements.txt

script:
  - pytest

notifications:
  email: false
```

### Integrating Travis CI with GitHub

1. Push the project to GitHub.
2. Sign in to [Travis CI](https://www.travis-ci.com/).
3. Connect your GitHub account.
4. Enable Travis CI for this repository.
5. Push a commit to trigger an automated build.
6. Check the Travis CI dashboard for the build results.

## Django Administration

The Django administration interface is available at:

http
