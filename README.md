Here’s the full one-click copyable version:

# Address Book API

A clean, minimal **Address Book API** built with **FastAPI** and **SQLite**.  
Users can **create, update, delete addresses**, and **search for addresses within a specific distance**.  

This project demonstrates a well-structured FastAPI application with proper separation of concerns, logging, and database management.

---

## ✅ Features

- Add, update, delete addresses
- Retrieve addresses by coordinates
- Search addresses within a given distance
- SQLite database for persistent storage
- Auto-generated Swagger UI for API testing

---

## 📂 Project Structure


address-book-api/
│
├── app/
│ ├── main.py
│ │
│ ├── api/
│ │ └── routes.py # All API endpoints
│ │
│ ├── core/
│ │ ├── config.py # Configuration settings
│ │ └── logging_config.py # Logging setup
│ │
│ ├── db/
│ │ ├── database.py # SQLite setup and session
│ │ └── models.py # SQLAlchemy models
│ │
│ ├── schemas/
│ │ └── address.py # Pydantic schemas
│ │
│ ├── services/
│ │ └── address_service.py # Business logic
│ │
│ └── init.py
│
├── requirements.txt
├── .gitignore
└── README.md


---

## ⚙️ Setup & Run Instructions

**Compatible Python versions:** 3.10, 3.11, 3.12, 3.13 (64-bit recommended)

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/address-book-api.git
cd address-book-api
2️⃣ Create a Virtual Environment
python -m venv venv
3️⃣ Activate the Virtual Environment

PowerShell:

Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
venv\Scripts\Activate.ps1

Command Prompt:

venv\Scripts\activate.bat
4️⃣ Install Dependencies
pip install --upgrade pip
pip install -r requirements.txt


5️⃣ Run the Application
uvicorn app.main:app --reload

--reload allows the server to restart automatically on code changes

The API will be available at: http://127.0.0.1:8000

6️⃣ Test the API (Swagger UI)

Open in your browser:

http://127.0.0.1:8000/docs

Available endpoints:

Method	Endpoint	Description
POST	/addresses/	Add a new address
GET	/addresses/	List all addresses
GET	/addresses/{id}	Retrieve a single address
PUT	/addresses/{id}	Update an address
DELETE	/addresses/{id}	Delete an address
GET	/addresses/search/	Search addresses within a distance
7️⃣ Stop the Server

Press CTRL + C in the terminal.

8️⃣ Notes

The API uses SQLite (addresses.db) by default.

.gitignore ensures venv/, __pycache__/, and addresses.db are not uploaded.

For production, you can replace SQLite with PostgreSQL or MySQL by updating DATABASE_URL in app/db/database.py.

Logging is configured in app/core/logging_config.py for easy debugging.

📝 Author

Dashrath Paswan
Email: dasrath1213@gmail.com
