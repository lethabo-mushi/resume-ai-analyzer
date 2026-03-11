# AI Resume Skill Analyzer

## Overview

The AI Resume Skill Analyzer is a Python-based application that evaluates a resume by detecting technical skills and comparing them with a predefined list of relevant data and technology skills. The goal of the project is to demonstrate how Natural Language Processing (NLP) can be used to automatically analyze text and generate useful insights from resumes.

The application allows users to upload a resume in text format and receive a **skill match score**, a list of **detected skills**, and **missing skills** that may be important for technology-related roles.

This project demonstrates practical applications of Python, NLP, and simple AI-driven analysis in the recruitment and hiring process.

---

## Features

* Upload a resume in `.txt` format
* Automatically detect technical skills from the resume
* Calculate a resume **match score**
* Display detected and missing skills
* Simple interactive web interface

---

## Technologies Used

* Python
* Pandas
* spaCy (Natural Language Processing)
* Streamlit (Web Application Framework)

---

## How It Works

1. The user uploads a resume file.
2. The application reads the text from the resume.
3. The NLP model processes the text.
4. The system searches for predefined technical skills.
5. A match score is calculated based on detected skills.
6. The app displays:

   * Resume match score
   * Detected skills
   * Missing skills

---

## Project Structure

```
resume-ai-analyzer
│
├── app.py
├── README.md
```

---

## Installation

1. Clone the repository or download the project folder.

2. Install the required Python libraries:

```
pip install pandas spacy streamlit
```

3. Install the spaCy language model:

```
python -m spacy download en_core_web_sm
```

---

## Running the Application

Run the following command in the terminal:

```
streamlit run app.py
```

A browser window will open automatically with the application interface.

---

## Example Output

Resume Match Score: 78%

Detected Skills:

* Python
* SQL
* Machine Learning
* Data Analysis

Missing Skills:

* Power BI
* Statistics

---

## Future Improvements

* Support PDF resume uploads
* Add job description matching
* Improve skill detection using advanced NLP techniques
* Create a larger skill database
* Add visualization dashboards

---

## Author

Lethabo Mushi
BSc Computer Science Graduate
Aspiring Data Scientist
