# OpticAid - Django Backend

Welcome to the OpticAid project! This repository contains the backend code for OpticAid, built using Django.

## 🚀 Getting Started

Follow the steps below to set up and run the project in your local development environment.

---

## 🔧 Prerequisites

- Python 3.11.9
- Git
- Virtualenv
- PostgreSQL (for production)
- SQLite (default for development)

---

## 🌀 Clone the Repository

```bash
git clone https://github.com/AtifChaudary/opticAid.git
cd opticAid
```

## 🐍 Setting up Virtual Environment

macOS/Linux
```bash
python3 -m venv env
source env/bin/activate
```

Windows (Command Prompt)
```bash
python -m venv env
env\Scripts\activate
```

Windows (PowerShell)
```bash
python -m venv env
.\env\Scripts\Activate.ps1
```

## 📦 Install Dependencies

 Make sure you're in the virtual environment, then run:
```bash
pip install -r requirements.txt
```

## ⚙️ Environment Configuration

 Create a `.env` file in the root directory of the project.
```bash
env=local
#env=prod
DB_HOST=localhost
DB_PORT=5432
DB_NAME=opticAid
DB_USER=postgres
DB_PASSWORD=12345678
```
## 📝 Note:

Change `env=local` to `env=prod` to use `PostgreSQL` instead of `SQLite`.

In `prod` mode, make sure to set the appropriate `DATABASE` settings for `PostgreSQL`.

## 🔄 Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 🧪 (Optional) Create Superuser

```bash
python manage.py loaddata apps/authentication/fixtures/seed_doctors.json
```

## ▶️ Run the Development Server

```bash
python manage.py runserver
```

Visit: http://localhost:8000

## 🛠 Additional Tips

To deactivate the virtual environment:
```bash
deactivate
```

## 📝 License

This project is licensed. For more information, contact +971 52 211 4607.

<br>