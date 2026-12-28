# OpticAid — AI-Powered Eye Disease Detection

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2-092E20?logo=django&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-2.6-EE4C2C?logo=pytorch&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite&logoColor=white)
![Project](https://img.shields.io/badge/Project-Final%20Year%20Project-blue)

## Overview

OpticAid is an AI-based web application designed to explore the use of deep learning in eye disease detection. The system integrates image-based disease prediction with a web platform supporting patient and doctor interactions.

The application incorporates separate PyTorch models for front-eye and back-eye image analysis, alongside authentication, appointment management and medical reporting modules.

The project demonstrates the integration of artificial intelligence, computer vision and full-stack web development within a healthcare-oriented application.

## Project Objectives

- Explore deep learning techniques for eye disease detection.
- Integrate trained image classification models into a web application.
- Provide separate interfaces for patients and doctors.
- Support appointment and medical report management.
- Provide an accessible interface for image-based eye disease screening.

## Key Features

| Feature | Description |
|---|---|
| Front-eye analysis | Image-based prediction using a dedicated PyTorch model. |
| Back-eye analysis | Image-based prediction using a separate PyTorch model. |
| User authentication | Account registration and login functionality. |
| Patient portal | Patient-facing application interface. |
| Doctor portal | Dedicated interface for healthcare professionals. |
| Appointment management | Appointment scheduling and management modules. |
| Medical reporting | Report management functionality. |
| Disease information | Information relating to eye diseases and treatments. |
| Database integration | SQLite for local development and optional PostgreSQL configuration. |
| Environment configuration | Environment-based management of application settings. |


## Application Screenshots

### Website and Services

<table>
  <tr>
    <td align="center" width="50%">
      <img src="docs/screenshots/01-website/01-homepage.jpg" width="100%" alt="OpticAid Homepage">
      <br><b>Homepage</b>
    </td>
    <td align="center" width="50%">
      <img src="docs/screenshots/01-website/05-services-overview.jpg" width="100%" alt="Services Overview">
      <br><b>Services Overview</b>
    </td>
  </tr>
</table>

### Authentication and Patient Portal

<table>
  <tr>
    <td align="center" width="50%">
      <img src="docs/screenshots/02-authentication/11-login.jpg" width="100%" alt="Login Interface">
      <br><b>User Authentication</b>
    </td>
    <td align="center" width="50%">
      <img src="docs/screenshots/03-patient-dashboard/12-patient-dashboard.png" width="100%" alt="Patient Dashboard">
      <br><b>Patient Dashboard</b>
    </td>
  </tr>
</table>

### AI-Powered Eye Disease Detection

<table>
  <tr>
    <td align="center" width="50%">
      <img src="docs/screenshots/04-disease-detection/13-image-type-selection.png" width="100%" alt="Eye Image Selection">
      <br><b>Eye Image Type Selection</b>
    </td>
    <td align="center" width="50%">
      <img src="docs/screenshots/04-disease-detection/15-prediction-result.png" width="100%" alt="AI Prediction Results">
      <br><b>AI Prediction Results</b>
    </td>
  </tr>
</table>

### Appointment Management and Doctor Portal

<table>
  <tr>
    <td align="center" width="50%">
      <img src="docs/screenshots/05-appointments/22-appointment-form.png" width="100%" alt="Appointment Booking">
      <br><b>Appointment Booking</b>
    </td>
    <td align="center" width="50%">
      <img src="docs/screenshots/06-doctor-dashboard/27-doctor-dashboard.png" width="100%" alt="Doctor Dashboard">
      <br><b>Doctor Dashboard</b>
    </td>
  </tr>
</table>

---

## Technology Stack

| Category | Technologies |
|---|---|
| Programming language | Python 3.11 |
| Backend framework | Django 5.2 |
| Deep learning | PyTorch, Torchvision |
| Image processing | Pillow, NumPy |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite, PostgreSQL |
| PDF reporting | WeasyPrint |
| Configuration | Python-dotenv |
| Version control | Git, GitHub, Git LFS |

## System Architecture

The application combines a Django-based web interface with trained deep learning models.

```mermaid
flowchart TD
    A[Patient or User] --> B[Web Interface]
    B --> C[Django Application]
    C --> D[Image Processing]
    D --> E[Front-Eye Model]
    D --> F[Back-Eye Model]
    E --> G[Prediction Results]
    F --> G
    G --> B
    C --> H[Database]
    C --> I[Appointment Management]
    C --> J[Medical Reporting]
    K[Doctor] --> B
```

This diagram represents the high-level conceptual architecture of the application.

## Project Structure

```text
OPTIC-AID/
│
├── apps/
│   ├── authentication/
│   ├── customer_portal/
│   ├── doctor_portal/
│   └── website/
│
├── opticAid/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── static/
│   ├── css/
│   ├── images/
│   ├── javascript/
│   ├── fronteye.pth
│   └── backeye.pth
│
├── templates/
├── .env.example
├── .gitattributes
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## Getting Started

### 1. Prerequisites

Ensure the following software is installed:

- Python 3.11
- Git
- Git LFS
- A code editor such as Visual Studio Code

PostgreSQL is optional because the application uses SQLite by default for local development.

### 2. Clone the Repository

```bash
git lfs install
git clone https://github.com/fatihaa77/OPTIC-AID.git
cd OPTIC-AID
git lfs pull
```

Git LFS is required to retrieve the trained PyTorch model files.

Access permission is required while the repository remains private.

### 3. Create a Virtual Environment

**Windows — PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux or macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

WeasyPrint may require additional operating-system dependencies. Refer to its official installation documentation if PDF-related dependencies fail to load.

### 5. Configure Environment Variables

Create a private `.env` file using the provided `.env.example` template.

**Windows — PowerShell**

```powershell
Copy-Item .env.example .env
```

**Linux or macOS**

```bash
cp .env.example .env
```

Generate a secure Django secret key:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Open `.env` and replace the secret-key placeholder with the generated value.

For local development, use the following configuration:

```ini
DJANGO_SECRET_KEY=your-generated-secret-key
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1

env=local
```

Never commit the private `.env` file to version control.

### 6. Initialize the Database

```bash
python manage.py migrate
```

To create a Django administrator account:

```bash
python manage.py createsuperuser
```

Follow the instructions displayed in the terminal.

### 7. Check the Application

```bash
python manage.py check
```

### 8. Start the Development Server

```bash
python manage.py runserver
```

Open the application in your browser:

http://127.0.0.1:8000/

The Django development server is intended for local development and testing only.

## Deep Learning Models

The repository contains two trained PyTorch model files.

| Model | Intended Purpose |
|---|---|
| `fronteye.pth` | Front-eye image analysis |
| `backeye.pth` | Back-eye image analysis |

Both model files are managed using Git Large File Storage (Git LFS).

Model architecture, training dataset details and independently verified evaluation metrics are not documented in this repository at present.

## Security and Privacy

The repository uses environment-based configuration to separate private credentials from application source code.

The following files are excluded from version control:

- Private environment files
- Local database files
- User-uploaded media
- Virtual environments
- Private account fixtures
- Temporary and cache files

The current configuration is intended for local development. A separate security review is required before production deployment.

## Future Improvements

- Explainable AI integration using Grad-CAM.
- Visual representation of prediction confidence.
- Independent model performance evaluation.
- Improved responsive user interface.
- Automated application and model testing.
- Enhanced security and deployment configuration.
- Extended documentation and usability evaluation.

<<<<<<< HEAD

=======
>>>>>>> 9e96fac72f3e97172dd5d23705b8b84660550ece
## Project Status

This repository contains the existing project implementation and is being maintained for academic and portfolio purposes.

Fresh-installation testing, model evaluation and production-readiness assessment are pending.

## Medical Disclaimer

OpticAid is an academic software project intended for educational and research purposes. It is not a clinically validated diagnostic system and should not be used as a substitute for professional medical examination, diagnosis or treatment.

