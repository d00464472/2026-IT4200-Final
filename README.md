# IT4200 Pokemon API Final Project

A small Flask API that returns Pokemon data as JSON.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the app

```bash
python app.py
```

The API runs at http://127.0.0.1:8000/

## Run the tests

```bash
pytest
```

## Endpoints

| Method | Path | Description |
| --- | --- | --- |
| GET | `/` | Welcome message and list of endpoints |
| GET | `/pokemon` | All Pokemon, optionally filtered with `?type=` |
| GET | `/pokemon/bug` | All Bug type Pokemon |
| GET | `/pokemon/<id>` | One Pokemon by id |
| GET | `/pokemon/name/<name>` | One Pokemon by name |
| GET | `/pokemon/<id>/evolution` | Evolution chain starting at that Pokemon |
| GET | `/pokemon/<id>/stats` | Base stats and stat total |
| GET | `/types` | Every type in the dataset |
| GET | `/areas` | Every region and its towns |
| GET | `/areas/<region>` | One region and its towns |
| GET | `/random` | A random Pokemon |
| GET | `/battle?first=<id>&second=<id>` | Compare two Pokemon by stat total |
| GET | `/health` | Check application health |
| POST | `/pokemon` | Add a Pokemon |


## Final Exam Tasks

## 1: Merge Conflict

- Created a branch called 'update-readme', changed the README project title on both that branch and main, merged to create a merge conflict and resolved it by combining both titles. Committed the resolved merge.

## 2: Semantic Versioning

- Created an annotated git tag of 1.0.0 to represent the initial release of the Pokemon API. Pushed the version tag to GitHub.

## 3: More Semantic Versioning

Patch
- Fixed Pokemon type filtering to include secondary types. Fixed Bug type endpoint to use the right dictionary key. Fixed Pokemon name searches to be case insensitive. Ran the unit tests to verify the bug fixes. Incremented the patch version.

Minor Release
- Added a GET /health endpoint to check application availability. Incremented the minor version.

## 4: Unit Tests

- Created test/test_bug_and_health.py Added 5 new tests. Tested Bug endpoint, Pokemon types, count, and health endpoint. Ran the pytest test suite.

## 5: GitHub Workflow

- Created .github/workflows/main.yml. Configured GitHub actions to run on pushes and pull requests to main. Configured the workflow to use an Ubuntu runner with Python 3.12. Added a step to install dependencies from requirements.txt. Added a step to automatically run the pytest test suite. Implemented continuous integration to automaticaly test code changes.

## 6: Update GitHub Workflow

- Updated the existing GitHub workflow to trigger on version tags. Added a release job that depends on the test job. Configured releases to only be created when a version tag is pushed. Configured permissions to allow GitHub actions to create releases. Automated GitHub release creation and release notes. Implemented continuous delivery by requiring tests to pass before releasing a new version.

### 7: Dockerfile

- Created a Dockerfile using the Python 3.12 slim base image. Configured the working directory and installed the required dependencies. Configured the container to run the Flask application on port 8000.

#### Build and Run Docker Container

```bash
docker build -t pokemon-api:1.1.1 .
docker run -d --name pokemon-api -p 8000:8000 pokemon-api:1.1.1
```

#### Test the Container

```bash
curl http://localhost:8000/health
```

#### Stop and Remove the Container

```bash
docker stop pokemon-api
docker rm pokemon-api
```
