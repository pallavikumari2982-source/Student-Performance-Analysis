# Student Performance Analysis Using Python

A beginner-friendly Data Science project that explores a sample student performance dataset using **Python, Pandas, Matplotlib and Seaborn**.

> **Important:** `data/student_performance.csv` contains synthetic sample data created for practice. It is not real student information. The analysis is descriptive and does not prove that one factor causes a higher or lower exam score.

## Features
- Loads a CSV dataset with Pandas
- Removes duplicate rows
- Handles missing numeric values using median imputation
- Creates performance categories
- Calculates summary statistics
- Generates three visualizations:
  - Exam score distribution
  - Study hours vs exam score
  - Correlation heatmap
- Exports a cleaned dataset and summary statistics

## Project structure
```text
student_performance_analysis/
├── data/
│   └── student_performance.csv
├── outputs/                  # Created after running the program
├── main.py
├── requirements.txt
└── README.md
```

## Requirements
- Python 3.9 or newer
- VS Code (recommended)

## Setup and run

1. Download or clone this repository.
2. Open the project folder in VS Code.
3. Open the terminal in VS Code.
4. (Optional but recommended) Create a virtual environment:

   **Windows**
   ```bash
   python -m venv .venv
   .venv\\Scripts\\activate
   ```

   **macOS/Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

5. Install the required libraries:
   ```bash
   pip install -r requirements.txt
   ```
6. Run the project:
   ```bash
   python main.py
   ```

The program creates an `outputs` folder containing charts, a cleaned CSV file and summary statistics.

## What I learned
- Reading and cleaning datasets
- Handling missing values
- Exploring data with Pandas
- Creating charts with Matplotlib and Seaborn
- Saving analysis results

## Future improvements
- Build an interactive dashboard with Streamlit
- Add filters for performance categories
- Try a machine-learning model after learning model evaluation

## Author
Add your name here.
