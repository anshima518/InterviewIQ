# InterviewIQ
# InterviewIQ 🎯

**InterviewIQ** is an AI-powered interview preparation platform designed to help students and job seekers evaluate and improve their interview readiness. It combines **GitHub profile analysis, resume analysis, speaking-skill evaluation, and mock interview preparation** into a single platform.

## 🚀 Features

### 1. GitHub Profile Analyzer

Analyze a GitHub profile and get insights into:

* Public repositories
* Followers and profile activity
* Repository descriptions
* Project quality indicators
* Stars and repository engagement
* Overall GitHub profile score

### 2. Resume Analyzer 📄

Analyze your resume and identify areas for improvement, including:

* Skills and keywords
* Projects
* Experience
* Resume completeness
* Areas that can be improved for job applications

### 3. Speaking Skills Judge 🎤

Evaluate interview speaking performance based on factors such as:

* Speaking clarity
* Confidence
* Fluency
* Communication quality
* Overall speaking performance

### 4. Mock Interview 🤖

A dedicated section for interview practice where users can prepare for technical and HR interviews and improve their responses.

## 🛠️ Tech Stack

* **Python**
* **Flask**
* **HTML5**
* **CSS3**
* **JavaScript**
* **Jinja2**
* **GitHub API**
* **REST APIs**

## 📂 Project Structure

```text
InterviewIQ/
│
├── app.py
├── templates/
│   └── index.html
│
├── docs/
│   ├── 01_Project_Setup.md
│   ├── 02_Flask_Basics.md
│   └── 03_HTML_Jinja.md
│
├── static/
│   ├── css/
│   └── js/
│
├── README.md
└── requirements.txt
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
cd InterviewIQ
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python app.py
```

The application will be available at:

```text
http://127.0.0.1:5000
```

## 🔍 How It Works

1. The user opens the InterviewIQ web application.
2. The user selects the required analysis feature.
3. For GitHub analysis, the application accepts a GitHub username.
4. The Flask backend communicates with the GitHub API.
5. Relevant profile and repository information is processed.
6. The application calculates useful metrics and presents the results through the web interface.
7. Users can use the insights to improve their profile and interview preparation.

## 🎯 Objective

The main objective of InterviewIQ is to provide a **single platform for assessing and improving interview readiness**. Instead of manually checking different aspects of a candidate's profile, InterviewIQ brings GitHub, resume, communication, and interview preparation into one application.

## 🔮 Future Improvements

* AI-powered resume scoring
* ATS compatibility analysis
* Real-time mock interviews
* AI-generated interview questions
* Voice-based interview evaluation
* Personalized improvement recommendations
* Job-role-specific interview preparation
* Database integration for storing user progress
* Authentication and user profiles

## 👩‍💻 Author

**Anshima Kushwaha**

Chemical Engineering Student | Data Analytics & Technology Enthusiast

## 📌 Project Status

🚧 **Under Development** — New analysis and interview-preparation features can be added progressively.
