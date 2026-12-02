# IS601 Module 13: Assignment-JWT Login/Registration with Client-Side Validation & Playwright E2E 

## Objective
For this assignment, I implemented JWT-based authentication for user registration and login. Additionally, I created front-end pages for registration and login, implemented Playwright E2E tests, and maintained a CI/CD pipeline for automated testing and deployment to Docker Hub.

## My Github Repository
https://github.com/DesRoca/module13_assignment

## My Github Actions Workflow
https://github.com/DesRoca/module13_assignment/actions

## My DockerHub Image
https://hub.docker.com/repository/docker/desroca/601_module9/tags/9711985809520cf2cebd023c908622b63f1baddf/sha256-24c0a3cff6dfaaa86c625eab1709b715b96d3853f7f2c01a15047645524f7634

# Instructions

## Running the Application Locally

### Prerequisites
- Python 3.12
- PostgreSQL
- Docker Desktop
- Git

1. Clone the repository

git clone https://github.com/DesRoca/module13_assignment.git
cd module13_assignment

2. Create and activate a virtual environment

python3.12 -m venv venv
source venv/bin/activate

3. Install dependencies

python -m pip install --upgrade pip
pip install -r requirements.txt

4. Configure the database

The application uses PostgreSQL through SQLAlchemy. Configure the database connection using the DATABASE_URL environment variable or the existing database configuration in app/config.py.

Make sure PostgreSQL is running and the appropriate database has been created before starting the application.

5. Run the application

Start the FastAPI application with:

uvicorn app.main:app --reload

The application will be available at:
- Front-End Registration Page: http://localhost:8000/register
- Front-End Login Page: http://localhost:8000/login
- Swagger UI: http://localhost:8000/docs

## Authentication

The application includes registration and login functionality using JWT authentication.

- Users can register by providing their username, email, first name, last name, and password.
- Passwords are validated and securely hashed.
- Users can log in with their registered credentials.
- Successful login returns an access token.
- Invalid login attempts display an error message.

## Running Tests Locally

Run the complete test suite:

pytest

### Playwright End-to-End Tests

The authentication end-to-end tests use Playwright to test the registration and login pages through a browser.

Run the authentication tests with:

pytest tests/e2e/test_authentication.py -v

The tests cover:
- Successful user registration
- Successful user login
- Registration with a password that is too short
- Login with an incorrect password

## CI/CD Pipeline

The GitHub Actions workflow automatically runs when changes are pushed to the main branch or when a pull request is created.

The workflow includes:
- Running unit tests
- Running integration tests
- Running Playwright end-to-end tests
- Performing a Trivy security scan
- Building and pushing the Docker image to Docker Hub after the required jobs pass

The Docker image is deployed to Docker Hub after the tests and security scan complete successfully.

## Docker Hub

### Docker Hub Repository:
https://hub.docker.com/r/desroca/601_module9

Pull the latest image using:

docker pull desroca/601_module9:latest