
# AI Predictive Maintenance
## Tool Wear Degradation Analysis

**Developed by:** Princess Jherielle Correa  
**Program:** Bachelor of Science in Electronics Engineering  
**Institution:** Technological University of the Philippines – Manila  
**Topic:** AIM-01 – Tool Wear Degradation  
**Academic Year:** 2026

## Project Overview

This project presents a web-based AI Predictive Maintenance dashboard that analyzes tool wear degradation using the AI4I 2020 Predictive Maintenance Dataset.

It explores how tool wear varies across product types and how it is associated with rotational speed and torque.

## Dataset

- Dataset: AI4I 2020 Predictive Maintenance Dataset
- Number of records: 10,000
- Number of variables: 14
- Product types: L, M, and H
- Data type: Synthetic dataset

**Important limitation:** The dataset is synthetic. The UDI column is an observation identifier, not a machine identifier or chronological timestamp. Therefore, the analysis does not represent actual machine histories or prove causal relationships.

## Features

- User registration and login
- Secure password hashing
- Role-based student management
- Protected research dashboard
- Dataset loading and cleaning
- Descriptive statistical analysis
- Correlation analysis
- Product type comparison
- IQR-based outlier detection
- Three static visualizations
- Two interactive data animations
- Cleaned dataset preview
- User profile management

## Technologies Used

- Python
- Flask
- Flask-Login
- Flask-WTF
- Flask-SQLAlchemy
- SQLite
- Pandas
- NumPy
- Matplotlib
- Plotly
- Pillow

## Project Structure

```text
Final_Project_Correa/
│
├── app.py
├── analysis.py
├── forms.py
├── models.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── ai4i2020.csv
│
├── static/
│   ├── css/
│   ├── graphs/
│   ├── animations/
│   └── images/
│
├── templates/
│
└── instance/
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/jeryel-19/AI_Predictive_Maintenance_Correa.git
cd AI_Predictive_Maintenance_Correa
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the secret key

Create a local `.env` file:

```bash
python -c "import secrets; print('SECRET_KEY=' + secrets.token_hex(32))" > .env
```

Never upload your `.env` file to GitHub.

### 5. Run the application

```bash
python app.py
```

Open the application at:

http://127.0.0.1:5001/

## Research Question

How does tool wear vary across product types, and how is it associated with rotational speed and torque?

## Disclaimer

This project is an academic demonstration of data analysis and predictive maintenance concepts. Findings are based on a synthetic dataset and should not be interpreted as verified real-world machine performance.
