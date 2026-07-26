# Rural Health Assistant

A complete, responsive, and offline-capable virtual health assistant web application designed to support rural health clinics and communities. This project serves as a Social Internship engineering project, leveraging a Flask backend and a modern HTML/CSS/JS frontend to provide preliminary healthcare guidance based on common symptoms.

---

## ⚠️ Medical Disclaimer
> [!WARNING]
> This chatbot provides **basic health information only** and is **not** a substitute for professional medical advice, diagnosis, or treatment. It must **never** replace a professional doctor.

---

## Project Overview
In rural areas, access to primary healthcare clinics is often limited, and medical advice might not be readily available for daily concerns. The **Rural Health Assistant** aims to bridge this gap by offering a simple, responsive, and interactive virtual assistant that:
1. Helps users identify common health issues based on symptoms.
2. Directs users through a safe, rule-based diagnostic conversational flow.
3. Screens for critical emergency conditions (like chest pain, heavy bleeding, stroke) and immediately alerts the user to seek immediate professional clinical help.
4. Operates entirely offline without needing paid APIs, third-party LLMs, or active internet connectivity, making it suitable for low-connectivity rural environments.

---

## Features
- **Intelligent Rule-Based Flow**: Built-in state machine in the backend tracks symptom details (duration, intensity, secondary issues) for key conditions (Fever, Cough, Headache, Stomach Pain).
- **Emergency Screening**: Scans every message for emergency signals. If detected, triggers a **🚨 Emergency Detected warning card** styling in red.
- **Quick Symptoms Sidebar**: Fast selection of common symptoms (Fever, Cold, Cough, Headache, Stomach Pain, Vomiting, Diarrhea, Skin Allergy, Weakness, Body Pain) which automatically triggers relevant conversational lines.
- **Bilingual Interface (English & Hindi)**: Supports translation toggles for all UI components and chatbot responses. Proper Devanagari script is used for Hindi.
- **Premium Responsive UI**: Elegant layout featuring a light green healthcare theme, glassmorphic header/footer panels, dark mode toggle, smooth transitions, custom scrollbars, and mobile responsive collapsing sidebar.
- **Micro-Animations & Typing Indicators**: Features a bouncing typing indicator for natural conversation flow and slide-up animations for messages.
- **Utility Features**: Includes a **Clear Chat** button to reset conversations, a **Copy Response** button on message bubbles, and a **Daily Health Tips** pop-up modal.

---

## Technical Stack
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla, no frameworks or external JS CDNs required).
- **Backend**: Python Flask.
- **State Tracking**: JSON-based stateless token passed back-and-forth between client and Flask server.

---

## Installation & How to Run

### Prerequisites
- Python 3.8 or above installed.

### Steps to Run
1. Open a terminal/command prompt in the `health-assistant` project directory:
   ```bash
   cd "d:\Social internship\health-assistant"
   ```
2. Install the required Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the Flask application server:
   ```bash
   python app.py
   ```
4. Access the web application:
   Open your browser and navigate to `http://127.0.0.1:5000/`.

---

## Project Folder Structure
```text
health-assistant/
├── app.py             # Flask application & API route endpoints
├── responses.py       # Rule-based logic, translation maps, and emergency keywords
├── requirements.txt   # Backend dependency list (Flask)
├── README.md          # Project documentation
├── templates/
│   └── index.html     # Semantic single-page HTML layout
└── static/
    ├── style.css      # Premium style rules, animations, and dark mode classes
    └── script.js      # Client-side interactions, translations, markdown compilation
```

---

## Screenshots
*(Section dedicated to adding screenshots of Light Mode, Dark Mode, Emergency Warning banner, and Health Tip modal once deployed)*

- **Light Mode UI**: A welcoming, professional light-green workspace with a quick symptom grid.
- **Dark Mode UI**: Soft, battery-saving dark grey tones for comfortable nighttime reading.
- **Emergency Detected**: Highlighted red message card advising users to visit their nearest Primary Health Centre.

---

## Future Scope
- **Audio Output & Speech-to-Text**: Adding voice assistant support in regional languages (speech synthesis/recognition) to aid illiterate users.
- **Regional Languages Expansion**: Introducing support for Marathi, Bengali, Telugu, Tamil, and other local dialects.
- **PHC Locator**: Integrating offline location mapping to guide users to the nearest Primary Health Centre.
- **Doctor Teleconsultation Integration**: Bridging the virtual assistant with online consultation systems for secondary clinical evaluations.
