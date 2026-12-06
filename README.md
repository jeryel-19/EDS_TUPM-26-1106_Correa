# AI Predictive Maintenance
## Tool Wear Degradation Analysis

**Developed by:** Princess Jherielle M. Correa  
**Program:** Bachelor of Science in Electronics Engineering  
**Institution:** Technological University of the Philippines – Manila  
**Topic:** AIM-01 – Tool Wear Degradation  
**Academic Year:** 2026

## Project Overview

This project presents a web-based AI Predictive Maintenance dashboard that analyzes tool wear degradation using the AI4I 2020 Predictive Maintenance Dataset.

It explores how tool wear varies across product types and how it is associated with rotational speed and torque.

## Dataset

- **Dataset:** AI4I 2020 Predictive Maintenance Dataset
- **Source:** UCI Machine Learning Repository
- **Number of records:** 10,000
- **Number of variables:** 14
- **Product types:** L, M, and H
- **Data type:** Synthetic dataset
- **License:** CC BY 4.0

**Dataset URL:** https://archive.ics.uci.edu/dataset/601/ai4i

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
- Seaborn
- Plotly
- Pillow
- Python-dotenv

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
├── outputs/
│   ├── static/
│   ├── animations/
│   └── tables/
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
git clone https://github.com/jeryel-19/EDS_TUPM-26-1106_Correa.git
cd EDS_TUPM-26-1106_Correa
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

Open the application in your browser:

http://127.0.0.1:5001/

## Using the Application

1. Open the application in your browser.
2. Register a new user account.
3. Log in using your registered credentials.
4. Open the protected research dashboard.
5. Submit the dashboard analysis form to run the data analysis and generate the visualizations.
6. View the statistical results, dataset preview, and generated visualizations.
7. Open the interactive animations through the dashboard.
8. View or manage your profile through the profile page.

## Generated Outputs

The project generates the following research outputs:

**Static Visualizations**
- Tool wear distribution
- Tool wear by product type
- Tool wear versus torque

**Interactive Animations**
- Tool wear animation
