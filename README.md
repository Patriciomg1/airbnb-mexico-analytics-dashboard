# Airbnb Mexico | Interactive Data Analytics Dashboard

An exploratory data analytics project focused on Airbnb listings in Mexico. It combines **Python**, **Streamlit**, **Plotly**, and statistical modeling techniques to examine property features, visualize relationships, and experiment with predictive approaches.

> **Status:** Academic prototype. The Streamlit application is embedded inside a Jupyter notebook; some file paths and model options need further cleanup before this can be considered a production-ready app.

## Overview

This project provides an interactive environment for exploring Airbnb listing data in Mexico, including listing attributes such as accommodation capacity and available bedrooms/bathrooms. It demonstrates data exploration, interactive visualizations, and regression/classification workflows.

### Dashboard sections

| Section | Functionality |
| --- | --- |
| Dataset | Inspect the data and create line, bar, and box plots. |
| Feature Exploration | Explore selected categorical and numerical variables with interactive visualizations. |
| Simple Linear Regression | Fit and visualize relationships between two numeric variables. |
| Multiple Linear Regression | Analyze a target variable using multiple predictors. |
| Nonlinear Regression | Explore alternative mathematical curves using SciPy's `curve_fit`. |
| Logistic Regression | Demonstrate a classification workflow, confusion matrix, and evaluation metrics. |

These features are represented in the existing notebook code; not every possible user-selected variable combination has been tested.

## Tech stack

- **Python** for data processing and analysis
- **pandas, NumPy** for data manipulation
- **Streamlit** for the dashboard interface
- **Plotly, Matplotlib, Seaborn** for visualizations
- **scikit-learn** for machine learning and model evaluation
- **SciPy** for nonlinear curve fitting
- **funpymodeling** for exploratory analysis
- **Jupyter Notebook** for development

## Repository structure

```text
.
├── Dashboard_mexico.ipynb    # Analysis notebook; contains Streamlit app source
├── mexico_limp.csv.zip       # Compressed dataset
├── Airbnb_Logo.png           # Visual asset
└── README.md                 # Project documentation
```

**Note:** `app.py` is not currently stored as a separate file in this repository. The notebook creates it via a `%%writefile app.py` cell.

## Run locally

### 1. Clone the project

```bash
git clone https://github.com/Patriciomg1/Actividad-5-final-Dashboard-.git
cd Actividad-5-final-Dashboard-
```

### 2. Set up Python

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install notebook streamlit plotly pandas numpy matplotlib seaborn scipy scikit-learn funpymodeling pillow
```

On Windows, activate the environment with `.venv\Scripts\activate`.

### 3. Prepare the dataset

Extract `mexico_limp.csv.zip` into the project directory. The Streamlit app expects:

```text
mexico_limp.csv
```

Check the filename inside the ZIP first. An earlier notebook cell references `mexico_limpio.csv`, which differs from the filename used by the Streamlit application. That exploratory cell may require adjustment before running the notebook from start to finish.

### 4. Generate the Streamlit application

```bash
jupyter notebook Dashboard_mexico.ipynb
```

Run the notebook cell beginning with `%%writefile app.py`. This generates `app.py` in your working directory.

### 5. Launch the dashboard

```bash
streamlit run app.py
```

Streamlit should display a local URL to open in your browser.

**Troubleshooting:** The notebook includes Google Colab / local tunneling commands, but these are unnecessary for local execution. It also references an image filename with different capitalization than `Airbnb_Logo.png`; check the path if you enable image loading. Certain modeling options may need further debugging.

## Analytical approach

1. **Explore:** inspect available variables and distributions.
2. **Visualize:** investigate relationships across listing attributes.
3. **Model:** experiment with simple, multiple, and nonlinear regression techniques.
4. **Classify:** demonstrate a logistic-regression pipeline with train/test splitting and classification metrics.
5. **Interpret:** identify patterns and assess the limitations of each method.

### Methodology limitations

This is an educational project, **not a validated commercial forecasting system**. Numeric target selection, classification binning, statistical assumptions, and some metric calculations require careful review. The existing logistic-regression section includes assumptions about binary outcomes that may not hold for every dataset selection. No independently verified model-performance or business-impact figures are claimed here.

## Suggested next improvements

- Move the application source into a standalone `app.py`.
- Standardize dataset paths and image filenames.
- Add a version-pinned `requirements.txt` and automated smoke tests.
- Handle missing values and user-selected variables consistently.
- Validate model assumptions and evaluate regression/classification with appropriate metrics.
- Add verified dashboard screenshots and, optionally, a public Streamlit demo.
- Record the dataset's original source, license, collection dates, and redistribution permissions.

## Data and attribution

The repository contains a compressed dataset used for an academic project. **Its original source and redistribution license have not yet been verified.** Check provenance and permissions before reusing or redistributing the data.

This is an independent educational project. It is **not affiliated with or endorsed by Airbnb**.

## About the author

**Patricio Mijares González**  
Business Intelligence | Data Analytics | Finance

- [GitHub](https://github.com/Patriciomg1)
- [Portfolio](https://patriciomg1.github.io/)
- [LinkedIn](https://www.linkedin.com/in/patricio-mijares-gonz%C3%A1lez-21a290278/)

---

*Developed as an academic project and documented for professional portfolio review.*
