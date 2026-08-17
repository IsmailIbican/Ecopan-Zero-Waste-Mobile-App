# EcoPantry: Zero-Waste Smart Inventory Management System

## 1. Project Overview
EcoPantry is a comprehensive, full-stack mobile application designed to mitigate household food waste through intelligent inventory tracking and context-aware recipe generation. Developed as a monorepo, the system utilizes a modern technology stack featuring a Flutter-based cross-platform mobile client and a highly performant Python/FastAPI backend infrastructure. 

The primary objective of this system is to provide real-time expiration tracking, automated data entry via barcode scanning, and AI-driven culinary recommendations based strictly on available inventory.

## 2. System Architecture

The repository is structured as a monorepo, decoupling the client-side application from the server-side logic while maintaining a unified version control environment.

### 2.1. Client-Side (Frontend)
*   **Framework:** Flutter (Dart)
*   **Key Dependencies:** `mobile_scanner` (hardware camera integration), `http` (RESTful API communication), `intl` (date-time localization).
*   **Design Pattern:** Component-based UI architecture focusing on clean data separation and responsive design methodologies.

### 2.2. Server-Side (Backend)
*   **Framework:** FastAPI (Python) for asynchronous, high-throughput REST API endpoints.
*   **Database:** PostgreSQL, interfaced via SQLAlchemy ORM for robust relational data management.
*   **Task Scheduling:** APScheduler for automated background processes, specifically monitoring expiration dates and state changes.
*   **Artificial Intelligence:** Google Gemini API (1.5 Flash) integration. The backend processes the current user inventory matrix and constructs dynamic prompts to generate waste-reducing recipe suggestions.
*   **External APIs:** OpenFoodFacts API for rapid product metadata retrieval via EAN/UPC barcode decoding.
*   **Infrastructure:** Containerized environment using Docker and Docker Compose for predictable deployment.

## 3. Core Functionalities

*   **Algorithmic Expiry Tracking:** The system calculates the delta between the current date and the recorded expiration date, triggering automated state changes (e.g., categorizing items as "critical" if expiration is within 3 days).
*   **Automated Data Acquisition:** Hardware-accelerated barcode scanning retrieves standardized product names, reducing manual input errors.
*   **Generative AI Recipe Engine:** Instead of static recipe databases, the backend queries a Large Language Model (LLM) using the user's specific, unexpired inventory to return highly personalized recipe instructions.
*   **CRUD Operations:** Full Create, Read, Update, and Delete capabilities for virtual pantry management, optimized for minimal latency.

## 4. Repository Structure

```text
EcoPantry/
├── backend/                  # FastAPI Application Directory
│   ├── app/                  # Application source code (models, routes, main.py)
│   ├── requirements.txt      # Python dependencies
│   ├── Dockerfile            # Container configuration for backend
│   └── .env                  # Environment variables (Ignored by Git)
├── frontend/                 # Flutter Application Directory
│   ├── lib/                  # Dart source code (screens, widgets, services)
│   ├── pubspec.yaml          # Flutter dependencies
│   └── android/              # Native Android configuration
├── docker-compose.yml        # Orchestration for PostgreSQL and Backend
├── .gitignore                # Global Git ignore rules
└── README.md                 # Project documentation
```

## 5. Development and Deployment Setup

### 5.1. Prerequisites
Ensure the following tools are installed in your development environment:
*   Docker and Docker Compose
*   Python 3.10+
*   Flutter SDK (stable channel)
*   Git

### 5.2. Environment Configuration
Create a `.env` file in the `backend/` directory. This file is excluded from version control for security purposes.

```env
DATABASE_URL=postgresql://user:password@localhost:5432/ecopantry_db
GEMINI_API_KEY=your_google_genai_api_key_here
```

### 5.3. Initializing the Infrastructure (Database)
Navigate to the root directory and initialize the database container:

```bash
docker-compose up -d
```

### 5.4 Running the Backend Server : 

Navigate to the backend directory, install the required dependencies, and execute the server:

```bash 
cd backend 
pip install -r requirements.txt
uvicorn app.main:app --reload
```
The API documentation (Swagger UI) will be accessible at http://localhost:8000/docs.

### 5.5 Compiling the Client Application
Open a separate terminal instance, navigate to the frontend directory, fetch packages, and deploy to a connected device or emulator:

```bash
cd frontend
flutter pub get
flutter run
```
