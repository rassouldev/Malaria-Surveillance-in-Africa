# Malaria Surveillance in Africa – Example: Djibouti

## Data Extraction, Epidemiological Analysis and Predictive Modeling


# Abstract

Malaria remains a major public health challenge in many regions of
Africa. Understanding the **temporal and spatial distribution of malaria
cases** is essential for improving surveillance systems and guiding
public health interventions.

This project provides an **open science framework for malaria data
extraction, analysis, visualization, and prediction in Djibouti**. Using
regional malaria surveillance data collected over multiple years, this
repository enables:

-   epidemiological trend analysis
-   incidence estimation
-   seasonal pattern detection
-   visualization of malaria dynamics
-   machine learning--based outbreak prediction
-   support for data-driven decision-making in malaria control programs

The repository promotes **reproducible research practices in global
health analytics and AI for epidemiology**.


# 1. Research Objectives

-   Analyze the **temporal evolution of confirmed malaria cases** by
    region.
-   Estimate **incidence rates per 1000 inhabitants** using regional
    population data.
-   Identify **seasonal trends and epidemic peaks**.
-   Monitor **epidemiological alert thresholds**.
-   Generate **visual analytics** for malaria surveillance.
-   Develop a **machine learning early warning system** for outbreak
    detection.


# 2. Scientific Context

Malaria surveillance systems rely on routine epidemiological data to
detect changes in disease transmission and guide interventions.

However, surveillance datasets often require:

-   data cleaning
-   normalization
-   incidence computation
-   visualization
-   predictive modeling

This project proposes a **data science and AI workflow applied to
malaria epidemiology** to support transparent and reproducible research.


# 3. Project Structure

    Project_Djibouti/

    ├── Data/
    │   ├── Dataset.xlsx
    │   └── Extract_Data_analyse.xlsx
    │
    ├── Graphiques/
    │   ├── analyse_complete_<region>.png
    │   └── heatmap_incidence_<region>.png
    │
    ├── Script/
    │   ├── analyse.ipynb
    │   ├── Analyse.py
    │   └── extract_data.ipynb
    │
    ├── ML/
    │   └── malaria_early_warning_model.py
    │
    ├── .gitignore
    ├── README.md
    └── requirements.txt


# 4. Data Description

## Data Source

Malaria surveillance data provided by the **Djibouti Ministry of
Health**.

## Main datasets

  File                        Description
  Dataset.xlsx                Raw malaria surveillance dataset
  Extract_Data_analyse.xlsx   Cleaned and processed dataset

## Key variables

  Variable                -  Description
  Region                  -  Administrative region
  Mois                    - Month
  Annees                  - Year
  Cas confirmes           - Confirmed malaria cases
  Population              - Regional population
  Seuil alerte            - Alert threshold
  Seuil epidemiologique   - Epidemic threshold

Population estimates are stored in the **Population sheet** of
Dataset.xlsx and are used to compute **incidence per 1000 inhabitants**.


# 5. Methodology

The analytical workflow follows three main stages.

## 5.1 Data Extraction and Cleaning

Notebook:

    Script/extract_data.ipynb

Steps:

1.  Column normalization
2.  Removal of accents and special characters
3.  Region name standardization
4.  Numeric conversion
5.  Incidence calculation

Output:

    Extract_Data_analyse.xlsx


## 5.2 Epidemiological Analysis

Exploratory analysis includes:

-   distribution of malaria cases
-   incidence variability
-   regional comparisons
-   temporal trends

Key indicators:

-   confirmed malaria cases
-   monthly incidence
-   annual incidence
-   seasonal patterns


## 5.3 Data Visualization

Notebook:

    Script/analyse.ipynb

Generated outputs:

-   histograms
-   incidence boxplots
-   annual trends
-   seasonal thresholds
-   heatmaps (month × year)

Figures are saved in:

    Graphiques/


# 6. Machine Learning--Based Early Warning System


## Objective

Develop a **Random Forest model** for malaria outbreak detection using
routine surveillance data.


# Machine Learning Methodology

1.  Data preprocessing
2.  Outbreak definition using epidemiological threshold
3.  Feature engineering
4.  Train-test split
5.  Random Forest classification
6.  Model evaluation
7.  Feature importance
8.  SHAP explainability


# Core Libraries

``` python
import pandas as pd
import numpy as np

import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    confusion_matrix,
    classification_report,
    roc_auc_score,
    roc_curve
)

import shap
```


# Data Loading

``` python
df = pd.read_excel("Data/Extract_Data_analyse.xlsx")
```


# Data Cleaning

``` python
df = df.dropna()
df = df[df["Population"] > 0]
```


# Outbreak Definition

``` python
df["Outbreak"] = (
    df["Cas confirmes"] > df["Seuil epidemiologique"]
).astype(int)
```


# Feature Engineering

``` python
df_ml = pd.get_dummies(df, columns=["Region","Mois"], drop_first=True)

features = [
"Annee",
"Population",
"Moyenne mensuelle",
"Ecart-type",
"Seuil alerte",
"Seuil epidemiologique"
]

X = df_ml[features]
y = df_ml["Outbreak"]
```


# Train-Test Split

``` python
X_train, X_test, y_train, y_test = train_test_split(
X, y,
test_size=0.2,
stratify=y,
random_state=42
)
```


# Random Forest Training

``` python
model = RandomForestClassifier(
n_estimators=300,
max_depth=7,
class_weight="balanced",
random_state=42
)

model.fit(X_train, y_train)
```


# Model Evaluation

``` python
y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)[:,1]

print(confusion_matrix(y_test, y_pred))
print(classification_report(y_test, y_pred))
print("ROC AUC:", roc_auc_score(y_test, y_prob))
```


# Feature Importance

``` python
importances = pd.Series(
model.feature_importances_,
index=X.columns
).sort_values(ascending=False)

importances.plot(kind="barh")
```


# SHAP Explainability

``` python
explainer = shap.Explainer(model, X_train)
shap_values = explainer(X_test)

shap.plots.beeswarm(shap_values[:,:,1])
shap.plots.bar(shap_values[:,:,1])
```


# 7. Reproducibility

Clone repository:

    git clone https://github.com/rassouldev/Malaria-Surveillance-in-Africa.git
    cd Malaria-Surveillance-in-Africa

Install dependencies:

    pip install -r requirements.txt

Run notebooks:

    Script/analyse.ipynb

------------------------------------------------------------------------

# 8. Example Results

## Regional Analysis
![Analyse complète Djibouti Ville](/Graphiques/analyse_complete_djibouti_ville.png)

------------------------------------------------------------------------

## Heatmap

![Heatmap Djibouti Ville](/Graphiques/heatmap_incidence_djibouti_ville.png)

------------------------------------------------------------------------

## Machine learning

![Modeling](/Graphiques/ML.png)


# 9. Research Applications

This project can support:

-   malaria surveillance
-   outbreak detection
-   epidemiological monitoring
-   AI-driven epidemic prediction
-   global health data science

Future work:

-   climate-based malaria prediction
-   geospatial risk mapping
-   deep learning epidemic models


# 10. Open Science Contribution

This repository contributes to **open science in digital epidemiology**
by providing:

-   reproducible workflows
-   open machine learning models
-   transparent health analytics

Researchers and practitioners are encouraged to reuse and extend this
work.


# 11. Author

**Meissa SECK**

Sr. AI Engineer & Data Scientist | Digital Health Expert & Malaria ML Research | Scalable AI Systems for Public Health & Global Impact

**Dr DOUDOU SENE**
Physician, Public Health Specialist


Organization: Oomus

Email: rassouldev@gmail.com
