🏥 Patient Management System API

A fully functional FastAPI + MongoDB backend application for managing patient records with validation, computed BMI calculation, and complete CRUD operations.

This project demonstrates:

Async FastAPI architecture

MongoDB integration using Motor

Pydantic models with validation

Computed fields (BMI & health verdict)

Sorting and filtering

Proper error handling

Environment variable configuration

🚀 Tech Stack

FastAPI

MongoDB

Motor (Async MongoDB Driver)

Pydantic v2

Python 3.10+

dotenv for environment management

📌 Features
✅ Create Patient

Validates input fields

Automatically calculates:

BMI

Health verdict (Underweight / Normal / Obese)

✅ View All Patients

Returns structured response model

Async database fetch

✅ View Single Patient

Fetch by MongoDB ObjectId

Proper error handling

✅ Update Patient

Partial updates supported

Re-validates data using Pydantic

Returns updated document

✅ Delete Patient

Safe deletion with proper status codes

✅ Sort Patients

Sort patients by:

Height

Weight

BMI

Supports:

Ascending

Descending

📊 Computed Fields

The API automatically computes:

🧮 BMI
BMI = weight / (height²)
🩺 Verdict

< 18.5 → Underweight

< 25 → Normal

≥ 30 → Obese

🗂 Project Structure
FASTAPIS/
│
├── main.py
├── patients.json (optional sample data)
├── .env
├── .gitignore
├── pyproject.toml
├── README.md
🔐 Environment Variables

Create a .env file:

Mongo_url=your_mongodb_connection_string

Example:

Mongo_url=mongodb://localhost:27017

⚠️ Do NOT commit .env to GitHub.

▶️ Running the Project
1️⃣ Install Dependencies
pip install -r requirements.txt

(or if using uv/poetry based on pyproject)

2️⃣ Start Server
uvicorn main:app --reload
3️⃣ Access API Docs
http://127.0.0.1:8000/docs

Interactive Swagger UI available.

🧠 Learning Highlights

This project demonstrates:

Async database operations using Motor

Proper use of await

MongoDB cursor handling

Query building vs execution

Data validation with Pydantic

Computed fields in models

Production-style error handling

📌 API Endpoints
Method	Endpoint	Description
GET	/	API Welcome
GET	/about	About API
GET	/view	View all patients
GET	/patient/{id}	View single patient
GET	/sort	Sort patients
POST	/create	Create patient
PUT	/edit/{id}	Update patient
DELETE	/delete/{id}	Delete patient
🎯 Purpose

This project was built to strengthen backend development skills using:

FastAPI async architecture

MongoDB data modeling

Real-world CRUD design patterns