# AI Resume Analyzer using Python

## Project Overview
AI Resume Analyzer is a Python-based web application that analyzes a candidate's resume and compares it with a given job description.

It extracts text from PDF resumes, identifies technical skills, calculates text similarity, finds missing skills, and generates a downloadable analysis report.

The project helps job seekers understand how their resume matches the skills mentioned in a job description.

## Features
- Upload a resume in PDF format.
- Extract text from the uploaded resume.
- Identify technical skills from the resume.
- Compare resume content with a job description.
- Calculate text similarity percentage.
- Calculate skill match percentage.
- Identify missing skills.
- Download the analysis report as a CSV file.
- Simple and user-friendly Streamlit dashboard.

## Technologies Used
- Python
- Streamlit
- PyPDF2
- Scikit-learn
- Pandas

## Project Structure
```text
AI-Resume-Analyzer/
│
├── app.py
├── analyzer.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── utils/
    ├── __init__.py
    └── resume_parser.py
```

## Installation and Setup

### 1. Clone the repository
```bash
git clone https://github.com/athiyagulnar/AI-Resume-Analyzer.git
```

### 2. Open the project folder
```bash
cd AI-Resume-Analyzer
```

### 3. Create a virtual environment
```bash
python -m venv venv
```

### 4. Activate the virtual environment (Windows)
```bash
venv\Scripts\activate
```

### 5. Install the required packages
```bash
pip install -r requirements.txt
```

### 6. Run the application
```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal to use the application.

## How It Works
1. Upload a PDF resume.
2. Paste the job description.
3. Click the Analyze My Resume button.
4. View the text similarity and skill match scores.
5. Review the skills found and missing skills.
6. Download the analysis report.

## Important Note
The results are estimates based on TF-IDF text similarity and a predefined list of technical skills. They are not actual hiring decisions or a guarantee of job selection.

## Author
**Athiya Gulnar Pathan**

GitHub: https://github.com/athiyagulnar
