# AI Security Engineer Trainee – Assignment

## Assignment 1: Python and Database Tasks

This assignment covers working with REST APIs, processing data using Python, generating visualisations, and storing information in SQLite databases.

### Problem 1: Fetch Book Data from REST API

**Objective:** Fetch book information from an online REST API and store it in an SQLite database.

**Technologies:** Python, Requests, SQLite3

**Implementation:**
- Connected to the Open Library API.
- Retrieved book information in JSON format.
- Created a SQLite database and books table.
- Stored book details such as title, author, and publication year.

**Run:**
```bash
cd Assignment-1/Problem-1-Book-API
python main.py
```

### Problem 2: Student Performance Analysis

**Objective:** Fetch student performance data, calculate average scores, and generate a bar chart.

**Technologies:** Python, Requests, Matplotlib

**Implementation:**
- Retrieved student performance and student details from REST APIs.
- Grouped scores using student IDs.
- Calculated the average score for each student.
- Displayed student averages and generated a bar chart.

**Output:** `api_student_scores.png`

**Run:**
```bash
cd Assignment-1/Problem-2-Student-Scores
python main.py
```

### Problem 3: Import CSV Data into SQLite

**Objective:** Read user information from a CSV file and store it in an SQLite database.

**Technologies:** Python, CSV, SQLite3

**Implementation:**
- Created a CSV file containing user information.
- Read records using Python's CSV module.
- Created a users table in SQLite.
- Inserted user details into the database.
- Retrieved and displayed the stored records.

**Run:**
```bash
cd Assignment-1/Problem-3-CSV-SQLite
python main.py
```

### Overall Skills Demonstrated

- Python programming
- REST API integration
- JSON data handling
- CSV file processing
- SQLite database operations
- Data analysis and visualisation
- Basic error handling

## Most Complex Python Code – Weather Wizard: (https://github.com/Nsonali-246/weather_wizard/blob/main/weather_wizard.py)

## Most Complex Database Code – CSV to SQLite: (https://github.com/Nsonali-246/AI-Security-Engineer-Assignment/blob/main/Assignment-1/Problem-3-CSV-SQLite/main.py)

- Internship Code Confidentiality: During my internship at Alcatel-Lucent Enterprise, I gained exposure to technical data and telecom logs. The company's internal source code may contain confidential or proprietary information, so I am unable to share it. Problem 3 is my independent database implementation for this assignment.

## Assignment 2: AI and Machine Learning Concepts

This section covers my understanding of Artificial Intelligence and Machine Learning concepts.

**Topics included:**
- **Self-Assessment:** Evaluation of my knowledge of LLMs, Deep Learning, AI, and ML.
- **LLM Chatbot Architecture:** Explanation of the components and workflow of an LLM-based chatbot.
- **Vector Databases:** Overview of vector databases and selection of ChromaDB for a hypothetical AI-powered IT support chatbot.

**Folder:** `Assignment-2/`

## Assignment 3: Project Experience

### OpenCV-Based Enhanced Criminal Identification Mechanism

This project uses OpenCV, RetinaFace, and ArcFace for face detection and recognition.

**Key implementation areas:**
- Face detection from images and video streams.
- Facial feature extraction using ArcFace embeddings.
- Comparison against stored synthetic facial records.
- Displaying potential matching results.

**Technologies:** Python, OpenCV, RetinaFace, ArcFace, InsightFace, Django, Next.js.

**Project Link:** [https://github.com/Nsonali-246/OpenCV-Based-Criminal-Identification-Mechanism-]

**Folder:** `Assignment-3/`

## Repository Overview

| Folder / File | Description |
|---|---|
| `Assignment-1/` | Python programming tasks, REST API integration, student performance analysis, and SQLite database operations. |
| `Assignment-2/` | AI/ML self-assessment, LLM chatbot architecture, and vector database concepts. |
| `Assignment-3/` | Explanation of my OpenCV-Based Enhanced Criminal Identification Mechanism project. |
| `requirements.txt` | Python libraries required to run the assignment programs. |
| `README.md` | Overview and documentation of all three assignments. |