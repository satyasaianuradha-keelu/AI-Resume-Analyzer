# 📄 AI Resume Analyzer

An intelligent Resume Analyzer built using **Python** and **Streamlit** that helps job seekers evaluate their resumes against required job skills.

The application extracts skills from uploaded resumes, compares them with user-provided required skills, calculates a match percentage, generates an ATS score, visualizes results using a pie chart, and provides personalized improvement suggestions.

---

## 🚀 Features

### 📂 Resume Upload

Supports multiple resume formats:

* PDF (.pdf)
* Word Documents (.docx)
* Text Files (.txt)

### 🔍 Skill Extraction

Automatically extracts technical skills from the uploaded resume using a predefined skill database.

### ⚖️ Skill Matching

Compares extracted resume skills with user-provided required skills and identifies:

* ✅ Matched Skills
* ❌ Missing Skills

### 📊 Match Percentage

Calculates how well the resume matches the required skills.

### 🤖 ATS Score

Generates an ATS (Applicant Tracking System) score based on the skill match percentage.

### 🥧 Pie Chart Visualization

Displays a visual representation of:

* Matched Skills
* Missing Skills

### 💡 Resume Suggestions

Provides recommendations to improve the resume and increase job compatibility.

---

# 🛠️ Technologies Used

| Technology  | Purpose                   |
| ----------- | ------------------------- |
| Python      | Core Programming Language |
| Streamlit   | Web Application Framework |
| PDFPlumber  | PDF Text Extraction       |
| python-docx | DOCX File Processing      |
| Matplotlib  | Data Visualization        |
| Pandas      | Data Handling             |

---

# 📁 Project Structure

```text
ResumeAnalyzer/
│
├── app.py
├── analyzer.py
├── ats.py
├── skills.py
├── suggestions.py
└── README.md
```

### File Description

| File           | Description                    |
| -------------- | ------------------------------ |
| app.py         | Main Streamlit Application     |
| analyzer.py    | Resume Text & Skill Extraction |
| ats.py         | ATS Score Calculation          |
| skills.py      | Technical Skills Database      |
| suggestions.py | Resume Improvement Suggestions |

---

# ⚙️ Installation

## 1. Clone Repository

```bash
git clone https://github.com/yourusername/ResumeAnalyzer.git
```

## 2. Navigate to Project Folder

```bash
cd ResumeAnalyzer
```

## 3. Install Dependencies

```bash
pip install streamlit pdfplumber python-docx matplotlib pandas
```

---

# ▶️ Running the Application

Run the following command:

```bash
streamlit run app.py
```

If Streamlit is not recognized:

```bash
python -m streamlit run app.py
```

The application will open automatically in your browser.

Default URL:

```text
http://localhost:8501
```

---

# 📋 How to Use

### Step 1

Upload your resume file.

### Step 2

Enter required skills separated by commas.

Example:

```text
Python, SQL, React, AWS, Git
```

### Step 3

View the analysis report.

The application will display:

* Resume Match Percentage
* ATS Score
* Skills Detected
* Matched Skills
* Missing Skills
* Pie Chart Analysis
* Improvement Suggestions

---

# 📊 Example Output

### Required Skills

```text
Python, SQL, Git, AWS, React
```

### Resume Skills Found

```text
Python
SQL
Git
```

### Results

```text
Matched Skills:
Python
SQL
Git

Missing Skills:
AWS
React

Match Percentage:
60%

ATS Score:
80
```

---

# 💡 Suggestions Generated

* Add projects related to missing skills
* Include certifications
* Add GitHub profile
* Improve ATS-friendly formatting
* Include measurable achievements

---

# 🎯 Future Enhancements

* AI-Powered Resume Review
* Job Description Analysis
* Resume Ranking System
* Cover Letter Generator
* Interview Question Generator
* Skill Gap Analysis Dashboard
* Resume PDF Report Download
* OpenAI Integration

---

# 👨‍💻 Author

Developed as a Python + Streamlit project for learning:

* File Handling
* Data Analysis
* Visualization
* ATS Systems
* Resume Screening

---

# ⭐ Project Highlights

✅ Resume Upload

✅ Skill Extraction

✅ ATS Score Calculation

✅ Match Percentage Analysis

✅ Pie Chart Visualization

✅ Missing Skills Detection

✅ Resume Improvement Suggestions

✅ Streamlit Dashboard

✅ Beginner-Friendly Python Project

---

## 📜 License

This project is open-source and available for educational and learning purposes.
