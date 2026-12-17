# Employee Data Formatter

A Python-based Streamlit application designed to simplify employee data formatting by extracting selected fields and generating a standardized output containing the required 67 columns.

## Overview

The application allows users to:
- Upload employee data files.
- Preview the uploaded dataset.
- Select the required output columns.
- Reset selections to the default configuration.
- Format employee data into the predefined output structure.
- Preview the formatted output.
- Download the final output as a CSV file.

## Technology Stack

- **Python** – Core application logic
- **Streamlit** – User interface
- **Pandas** – Data reading and processing
- **Docker** – Application containerization

## Project Structure

```text
pf/
│
├── app.py
├── config.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
│
├── services/
│   ├── __init__.py
│   ├── reader.py
│   ├── processor.py
│   └── exporter.py
│
└── sample_data_generation/
```

### Module Description

| File               | Responsibility                                |
|---                 |---                                            |
| `app.py`           | Streamlit interface and application workflow  |
| `config.py`        | Required output column configuration          |
| `reader.py`        | Reads uploaded employee data                  |
| `processor.py`     | Processes and formats selected columns        |
| `exporter.py`      | Generates and verifies formatted output       |
| `requirements.txt` | Python dependencies                           |
| `Dockerfile`       | Docker image configuration                    |
| `.dockerignore`    | Excludes unnecessary files from Docker builds |

## Installation and Local Execution

### 1. Clone the repository

```bash
git clone <repository-url>
cd pf
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

Open:

`http://localhost:8501`

## Docker Setup

Docker can be used to run the application in an isolated container.

### Build the Docker image

```bash
docker build -t employee-formatter .
```

### Run the container

```bash
docker run -d -p 8501:8501 --name employee-formatter employee-formatter
```

### Access the application

`http://localhost:8501`

### Useful Docker Commands

```bash
docker ps
docker logs employee-formatter
docker stop employee-formatter
docker rm employee-formatter
```

## Application Workflow

1. Upload the employee dataset.
2. Preview the uploaded data.
3. Select the required output fields.
4. Initiate the formatting process.
5. Review the formatted dataset.
6. Download the resulting CSV file.

## Current Scope and Limitations

- The application focuses on employee data formatting and column extraction.
- The output follows the configured 67-column structure.
- The application is designed around the expected input data format.
- It is not a complete employee data validation or policy eligibility system.
- Production deployment, enterprise authentication and infrastructure configuration are outside the current application scope.

## Deployment

The application has been containerized using Docker and tested locally.

Production deployment requires an appropriate server or container environment, network configuration and approval from the organization's IT/DevOps team.
