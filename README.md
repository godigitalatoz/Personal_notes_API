🗒️ Personal Notes App — FastAPI + Streamlit

A simple Personal Notes Web App built with FastAPI (backend API) and Streamlit (frontend UI).
You can add, view, and delete notes — all stored temporarily in memory.

🚀 Features

✅ FastAPI backend to manage notes (GET, POST, DELETE)

✅ Streamlit frontend for a simple, interactive UI

✅ CORS enabled for backend–frontend communication

✅ Easy to run locally using uvicorn and streamlit

🧱 Project Structure
Personal_notes/
│
├── main.py                 # FastAPI backend
├── app.py                  # Streamlit frontend
├── requirements.txt        # Required dependencies
└── README.md               # Project documentation

⚙️ Setup Instructions
1. Clone the repository
git clone https://github.com/yourusername/Personal_notes.git
cd Personal_notes

2. Create and activate virtual environment
python -m venv .venv
.venv\Scripts\activate    # on Windows
# or
source .venv/bin/activate # on Mac/Linux

3. Install dependencies
pip install -r requirements.txt

🧩 Run the Backend (FastAPI)
uvicorn main:app --reload


FastAPI will start on:
👉 http://127.0.0.1:8000

Swagger UI Docs → http://127.0.0.1:8000/docs

ReDoc UI → http://127.0.0.1:8000/redoc

💻 Run the Frontend (Streamlit)

In a new terminal (keep backend running):

streamlit run app.py


Streamlit UI will start on:
👉 http://localhost:8501

🔗 API Endpoints
Method	Endpoint	Description
GET	/notes	Fetch all notes
POST	/notes	Add a new note
DELETE	/notes/{note_id}	Delete a note by ID
📦 Example Request

POST /notes

curl -X 'POST' \
  'http://127.0.0.1:8000/notes?note=My%20first%20note' \
  -H 'accept: application/json'


Response

{
  "id": 1,
  "note": "My first note"
}

🧠 How It Works

FastAPI acts as the REST API server, managing note data in memory.

Streamlit provides a lightweight web interface that calls the FastAPI endpoints using HTTP requests.

Both communicate locally through http://127.0.0.1.

🛠 Requirements
fastapi
uvicorn
streamlit


(These are already listed in your requirements.txt file.)

💡 Future Improvements

Save notes to a file or database (e.g., SQLite)

Add note editing support

User login & authentication

Cloud deployment (e.g., AWS or Render)
