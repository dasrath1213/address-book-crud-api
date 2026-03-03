# Address Book API

A minimal **Address Book API** built with **FastAPI** and **SQLite**.  
Users can **create, update, delete addresses**, and **search addresses within a given distance**.  

This project demonstrates clean Python code structure, proper API validation, and best practices for a FastAPI application.

---

## Features

- Add, update, delete addresses
- Retrieve addresses by coordinates
- Search addresses within a specified distance
- SQLite database for persistent storage
- Auto-generated Swagger UI for API testing

---

## Project Structure

address-book-api/
│
├── app/
│   ├── main.py          # FastAPI app and routes
│   ├── models.py        # SQLAlchemy models
│   ├── schemas.py       # Pydantic schemas
│   └── database.py      # SQLite database setup
├── requirements.txt     # Python dependencies
├── README.md            # Project instructions
└── .gitignore           # Ignore venv, __pycache__, addresses.db

---

##  Setup & Run Instructions

**Compatible Python versions:** 3.10, 3.11, 3.12, 3.13 (64-bit recommended)

###  Clone the Repository

git clone https://github.com/YOUR_USERNAME/address-book-api.git
cd address-book-api

###  Create a Virtual Environment

python -m venv venv

###  Activate the Virtual Environment

**PowerShell (if you get a policy error, first run this line):**

Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
venv\Scripts\Activate.ps1

**OR Command Prompt:**

venv\Scripts\activate.bat

###  Install Dependencies

pip install --upgrade pip
pip install -r requirements.txt

> **Note:** If you are using Windows + Python 3.13, make sure `pydantic==2.5.1` is in `requirements.txt` to avoid Rust compilation issues.

---

### Run the Application

uvicorn app.main:app --reload

- `--reload` automatically reloads the server on code changes.  
- The API will be available at: http://127.0.0.1:8000

---

###  Test the API (Swagger UI)

Open your browser and go to:

http://127.0.0.1:8000/docs

Endpoints available:

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /addresses/ | Add a new address |
| GET | /addresses/ | List all addresses |
| GET | /addresses/{id} | Retrieve a single address |
| PUT | /addresses/{id} | Update an address |
| DELETE | /addresses/{id} | Delete an address |
| GET | /addresses/search/ | Search addresses within a distance |

---

###  Stop the Server

Press `CTRL + C` in the terminal.

---

###  Notes

- The app uses **SQLite** (`addresses.db`) by default in the project root.
- `.gitignore` ensures `venv/`, `__pycache__/`, and `addresses.db` are **not uploaded** to GitHub.
- For production, you can replace SQLite with PostgreSQL or MySQL by updating `DATABASE_URL` in `app/database.py`.

---

### 📝 Author

Dashrath Paswan 
Email:dasrath1213@gmail.com
