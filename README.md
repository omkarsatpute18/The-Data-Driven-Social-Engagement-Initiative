# The Data-Driven Social Engagement Initiative

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange)
![NLP](https://img.shields.io/badge/NLP-TextBlob%20%7C%20NLTK-purple)
![Flask](https://img.shields.io/badge/Flask-Web%20Application-black?logo=flask)
![MySQL](https://img.shields.io/badge/MySQL-Database%20Design-blue?logo=mysql&logoColor=white)
![Validation](https://img.shields.io/badge/Dataset%20Validation-19%2F19-success)
![Dashboard](https://img.shields.io/badge/Local%20Dashboard%20Tests-8%2F8-success)

An end-to-end data science and social media analytics project that transforms raw YouTube engagement data into structured analytical insights through data preprocessing, exploratory data analysis, natural language processing, statistical analysis, exploratory machine learning, trend analysis, and an interactive Flask dashboard.

The project demonstrates the complete workflow of a practical data science application, from raw data collection and validation to model evaluation, analytical reporting, and dashboard development.

---

## Live Demo

- **[Interactive Dashboard](https://the-data-driven-social-engagement-i-nine.vercel.app/)**
- **[GitHub Repository](https://github.com/omkarsatpute18/The-Data-Driven-Social-Engagement-Initiative)**

The dashboard provides an interactive interface for exploring historical content performance, audience-response indicators, model scores, and trends.

The local application has been functionally tested. The hosted version should be checked for availability before use.

---

## Project Highlights

| Metric | Result |
|---|---:|
| Original video search records | 200 |
| Combined raw video records | 208 |
| Unique videos analyzed | 196 |
| Content categories | 10 |
| Total historical views | 574,104,795 |
| Average video engagement rate | 3.77% |
| Raw comments collected | 15,682 |
| Cleaned comments | 14,169 |
| Viral videos | 20 |
| Machine learning models evaluated | 2 |
| Encoded ML features | 29 |
| Datasets structurally validated | 19/19 |
| Local dashboard and API tests | 8/8 |
| MySQL database tables verified | 7/7 |

---

## Problem Statement

Social media platforms generate substantial amounts of engagement data. However, raw statistics such as views, likes, and comments do not necessarily explain content performance or audience response.

This project explores:

- How historical content performance varies across topics.
- Relationships between views, likes, comments, and engagement.
- Audience sentiment expressed in public comments.
- Patterns associated with historically high-performing content.
- The usefulness and limitations of machine learning for viral-content classification.
- Preliminary trends derived from search and hashtag observations.
- The presentation of analytical results through an interactive dashboard.

Rather than treating individual metrics as definitive indicators, the project combines multiple analytical approaches to provide a broader understanding of historical social media performance.

---

## Project Objectives

1. Collect and organize social media engagement data.
2. Clean, validate, and transform raw datasets.
3. Perform exploratory data analysis.
4. Extract sentiment and textual indicators using NLP.
5. Analyze relationships between engagement variables.
6. Define and investigate historically viral content.
7. Design controlled A/B experiments for future evaluation.
8. Build and compare machine learning baseline models.
9. Evaluate models using stratified cross-validation.
10. Generate exploratory topic-level analytical scores.
11. Develop preliminary trend analysis.
12. Design and verify a relational MySQL database prototype.
13. Develop an interactive Flask dashboard and summary API.
14. Make the offline analytical workflow reproducible.

---

## System Architecture

```mermaid
flowchart TD
    A[YouTube Data API Collection Scripts] --> B[Raw CSV Datasets]
    B --> C[Data Validation and Cleaning]
    C --> D[Master Video Dataset]
    D --> E[Feature Engineering]

    E --> F[Exploratory Data Analysis]
    B --> G[Comment Cleaning and NLP]
    E --> H[Statistical Analysis]

    G --> I[Video-Level NLP Dataset]
    E --> I
    I --> J[Viral Content Analysis]
    J --> K[ML Feature Engineering]
    K --> L[Train and Test Preparation]
    L --> M[Model Training and Evaluation]
    M --> N[Historical Model Scores]

    I --> O[Topic-Level Analysis]
    N --> O

    B --> P[Trend Analysis]
    O --> Q[Recommendation Reports]
    P --> Q

    F --> R[Analytical Reports]
    H --> R

    I --> S[Processed CSV Datasets]
    N --> S
    Q --> S

    S --> T[Flask Dashboard and Summary API]
    T --> U[Vercel Deployment Configuration]

    B -. Separate database prototype .-> V[MySQL Relational Schema]
```

The current dashboard uses processed CSV datasets as its data source.

MySQL is implemented as a separate relational database prototype and is not directly connected to the dashboard.

---

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python, SQL |
| Data Processing | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Statistical Analysis | SciPy, Statsmodels |
| Machine Learning | Scikit-learn |
| ML Models | Logistic Regression, Random Forest |
| NLP | TextBlob, NLTK, Rule-Based Text Analysis |
| Data Collection | YouTube Data API, Requests |
| Database | MySQL, MySQL Connector/Python |
| Backend | Flask |
| Frontend | HTML, CSS, JavaScript |
| Configuration | Python-dotenv, TOML |
| Version Control | Git, GitHub |
| Deployment | Vercel |

---

## Data Collection

The repository includes YouTube Data API collection scripts for:

- Video search results.
- Video statistics.
- Public video comments.

The existing dataset contains ten content categories and historical observations of video performance.

### Dataset Summary

| Dataset | Records |
|---|---:|
| Video search results | 200 |
| Video statistics | 200 |
| Combined video records | 208 |
| Unique master video records | 196 |
| Raw comments | 15,682 |
| Videos with collected comments | 181 |
| Trend observations | 3 |
| Content-series experiment records | 5 |

The existing datasets are sufficient to run the offline analytical workflow and dashboard without configuring live API credentials.

Live API collection was not independently re-tested during the latest functional audit.

---

## Data Cleaning and Processing

The data processing pipeline performs:

- Duplicate video identifier removal.
- Missing-value identification.
- Dataset consistency checks.
- UTC timestamp normalization.
- Comment cleaning and normalization.
- Dataset merging.
- Feature extraction.
- Engagement metric calculation.
- Final dataset validation.

### Master Dataset Generation

The master dataset is generated from the combined raw YouTube data.

```text
Original records:      208
Unique video records:  196
Duplicate removals:    12
Final dimensions:      196 x 8
```

The regeneration pipeline checks compatibility with the existing master dataset before overwriting it.

This prevents unexpected changes to previously generated analytical data.

### Feature Engineering

The processing pipeline generates additional variables including:

- Engagement rate.
- Like rate.
- Comment rate.
- Log-transformed views.

Engagement rate is calculated as:

```text
Engagement Rate = ((Likes + Comments) / Views) x 100
```

---

## Natural Language Processing

The NLP pipeline processes public comments to generate aggregate text-analysis indicators.

### Comment Preprocessing

```text
Raw comments:       15,682
Processed comments: 14,169
Removed comments:    1,513
```

Preprocessing involves handling duplicate and invalid records, normalizing text, and extracting text features.

### Sentiment Analysis

TextBlob is used to generate sentiment polarity scores and sentiment categories.

| Sentiment | Count | Percentage |
|---|---:|---:|
| Positive | 6,146 | 43.38% |
| Neutral | 5,662 | 39.96% |
| Negative | 2,361 | 16.66% |
| Total | 14,169 | 100% |

**Average comment sentiment score:** 0.0978

### Additional Text Indicators

Rule-based text analysis generates aggregate relatability and problem-awareness indicators.

| Indicator | Matching Comments | Percentage |
|---|---:|---:|
| Relatability | 607 | 4.28% |
| Problem awareness | 4,235 | 29.89% |

These indicators are based on textual patterns and should not be interpreted as verified psychological assessments or individual diagnoses.

### Video-Level Aggregation

The processed comment results are aggregated at the video level and combined with historical video statistics.

```text
Video NLP dataset dimensions: 196 x 18
```

---

## Exploratory Data Analysis

The exploratory data analysis pipeline investigates:

- Historical view distributions.
- Engagement rate distributions.
- Likes and comments.
- Topic-level performance.
- Publishing characteristics.
- Relationships between performance variables.
- Differences between historically viral and non-viral videos.

Generated visualizations are available in:

```text
reports/eda/
```

### Reports Include

- Views distribution.
- Log-transformed views distribution.
- Engagement rate distribution.
- Views versus likes.
- Views versus comments.
- Historical topic comparisons.
- Correlation matrix.
- Viral versus non-viral comparisons.

The dataset exhibits a strongly right-skewed view distribution, making median-based analysis useful alongside mean-based summaries.

---

## Statistical Analysis

Spearman rank correlation is used to examine associations between performance and audience-response variables.

| Variable | Spearman Correlation with Views |
|---|---:|
| Likes | 0.932 |
| Comments | 0.867 |
| Relatability indicator | 0.1585 |
| Engagement rate | 0.111 |
| Average sentiment | 0.0579 |
| Problem-awareness indicator | 0.0078 |

The results show strong historical associations between views, likes, and comments.

Other observed relationships are comparatively weak.

These findings are exploratory and observational. Correlation does not establish causation, and individual significance tests should be interpreted with consideration for multiple comparisons.

---

## Viral Content Analysis

Viral content is defined relative to the historical dataset using the 90th percentile of video views.

```text
Historical viral threshold: 4,278,044 views

Total videos:     196
Viral videos:      20
Non-viral videos: 176
```

| Class | Count | Percentage |
|---|---:|---:|
| Non-viral | 176 | 89.8% |
| Viral | 20 | 10.2% |

This is a dataset-specific analytical definition rather than a universal definition of virality.

The generated viral analysis dataset is used for exploratory machine learning.

---

## Machine Learning

The project implements experimental binary classification models to investigate whether historical viral-content patterns can be identified using content characteristics.

### Target Variable

```text
viral = 1
```

A video receives the positive label when its historical views meet or exceed the dataset's 90th percentile threshold.

### Machine Learning Features

The feature engineering pipeline includes:

- Topic.
- Publishing hour.
- Publishing day.
- Weekend indicator.
- Title length.
- Title word count.
- Question mark count.
- Exclamation mark count.
- Digit count.
- Uppercase character count.
- Binary title-characteristic indicators.

Direct performance metrics such as views, likes, and comment counts are excluded from the prediction features to reduce direct target leakage.

### Training and Testing

The dataset is divided using a stratified 80/20 train-test split.

```text
Total records:    196
Training records: 156
Testing records:   40
Encoded features:  29

Training positive examples: 16
Testing positive examples:   4
```

The preprocessing transformer is fitted on training data before transforming the testing partition.

### Models Implemented

- Logistic Regression.
- Random Forest Classifier.

Class-weight balancing is used to address the substantial class imbalance.

---

## Model Evaluation

### Holdout Test Results

| Metric | Logistic Regression | Random Forest |
|---|---:|---:|
| Accuracy | 0.6750 | 0.8500 |
| Precision | 0.1538 | 0.0000 |
| Recall | 0.5000 | 0.0000 |
| F1 Score | 0.2353 | 0.0000 |
| ROC-AUC | 0.5417 | 0.4236 |
| Average Precision | Not recorded | 0.1058 |

Although Random Forest achieved higher accuracy, it did not correctly identify any positive examples in the test partition.

Logistic Regression identified two of the four positive examples.

A majority-class baseline that always predicts non-viral achieves 90% accuracy on this test set, illustrating why accuracy alone is insufficient for evaluating an imbalanced dataset.

### Corrected Cross-Validation

The project uses five-fold stratified cross-validation on the training partition.

Encoding, imputation, and applicable scaling are fitted independently within the cross-validation pipelines.

| Metric | Logistic Regression | Random Forest |
|---|---:|---:|
| Mean Accuracy | 0.6609 | 0.7883 |
| Mean Precision | 0.1238 | 0.1050 |
| Mean Recall | 0.4000 | 0.2000 |
| Mean F1 Score | 0.1860 | 0.1364 |
| Mean ROC-AUC | 0.5000 | 0.4625 |
| Mean Average Precision | 0.1707 | 0.2049 |

### Model Selection

Logistic Regression is retained as the exploratory final model because of its comparatively better minority-class recall and F1 score.

Neither model currently demonstrates sufficiently reliable performance for production-grade prediction.

The relatively small sample size, limited features, class imbalance, and retrospective target definition restrict generalization.

The final historical scores are generated using a model fitted on the complete dataset. They are in-sample analytical scores, not independent validation results or calibrated probabilities of future performance.

A future evaluation should use newly collected data, a fixed or training-derived target definition, and an appropriate evaluation timeframe.

---

## Recommendation Engine

The project includes a heuristic-based analytical scoring system that combines historical statistics, aggregate textual indicators, and machine learning scores.

The pipeline generates:

- Topic-level performance summaries.
- Historical composite scores.
- Content characteristic summaries.
- Exploratory recommendation reports.
- Trend-aware analytical reports.

The topic recommendation script was restored during the latest project audit to regenerate its complete 18-column output dataset.

Min-max normalization is used in the reconstructed scoring implementation.

All recommendations should be treated as exploratory analytical outputs rather than validated predictions or guaranteed content-performance improvements.

The system does not perform individual audience profiling.

---

## Trend Analysis

The trend analysis pipeline uses historical search-volume and hashtag-volume observations.

It calculates:

- Normalized search scores.
- Normalized hashtag scores.
- Combined trend scores.
- Percentage growth between observations.
- Preliminary rising-topic indicators.

The existing trend dataset contains only three observations for one keyword.

Consequently, the analysis demonstrates the implementation of a trend-analysis workflow rather than a validated time-series forecasting system.

Missing initial-period growth values are expected because no previous observation exists.

---

## A/B Experiment Design

The project contains an experiment-design framework for comparing historical content characteristics such as:

- Short versus long content.
- Visual versus textual formats.
- Different posting periods.

The existing experiment-design dataset contains five records.

No controlled performance outcomes are available, so the project does not claim statistically significant A/B testing results or successful experimental interventions.

The generated experiment plan is available at:

```text
reports/statistics/ab_experiment_design.csv
```

---

## MySQL Database Prototype

The project includes a relational database schema designed to organize social media analytical records.

### Database Tables

| Table | Purpose |
|---|---|
| content | Stores content metadata |
| performance_metrics | Stores performance statistics |
| comments | Stores comment records |
| sentiment_results | Stores NLP results |
| trend_data | Stores historical trend observations |
| experiments | Stores experiment information |
| recommendations | Stores analytical recommendation records |

The schema includes primary keys and foreign-key relationships.

### Database Verification

All seven tables were confirmed in a running local MySQL 8.0 instance.

The database currently contains sample records in the content, performance metrics, and comments tables.

The remaining analytical tables are defined but were empty during verification.

### SQL Schema

```text
database/sql/social_engagement_db.sql
```

### Connection Verification

```bash
python verify_database.py
```

The verification script securely prompts for local MySQL credentials and checks database connectivity, table availability, and record counts.

No MySQL connection is required to launch the current CSV-based dashboard.

---

## Interactive Flask Dashboard

The project includes a responsive Flask dashboard for exploring processed analytical data.

### Dashboard Pages

| Page | Functionality |
|---|---|
| Overview | Key metrics, historical topic performance, and model-score distribution |
| Content | Video-level historical performance and analytical features |
| Audience & NLP | Aggregate sentiment and text-analysis indicators |
| Trend Analysis | Historical search and hashtag observations |
| Recommendations | Exploratory analytical summaries and historical scores |

### Example Dashboard Metrics

- 196 unique videos.
- 574.1 million historical views.
- 20 historically viral videos.
- 3.77% average video engagement rate.

### Application Routes

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Dashboard overview |
| GET | /content | Content analysis |
| GET | /audience | Audience and NLP analysis |
| GET | /trends | Trend analysis |
| GET | /recommendations | Analytical recommendations |
| GET | /api/summary | JSON summary API |

### API Example

After launching the application locally:

```text
http://127.0.0.1:5000/api/summary
```

The API returns project summary metrics and chart-ready analytical data in JSON format.

---

## Running the Project Locally

### Prerequisites

- Python 3.12 or later.
- Git.
- Internet access for installing dependencies.

The project was tested locally using Python 3.13.2.

MySQL is optional and is only required for database verification.

### Step 1: Clone the Repository

```bash
git clone https://github.com/omkarsatpute18/The-Data-Driven-Social-Engagement-Initiative.git
```

### Step 2: Navigate to the Project Directory

```bash
cd The-Data-Driven-Social-Engagement-Initiative
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source venv/bin/activate
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

Verify the installed dependencies:

```bash
python -m pip check
```

### Step 6: Start the Flask Dashboard

```bash
python -m flask --app dashboards.app run
```

### Step 7: Open the Dashboard

Visit:

```text
http://127.0.0.1:5000/
```

The dashboard uses the existing committed processed datasets.

It does not require model retraining, live YouTube API credentials, or an active MySQL connection for normal local operation.

To stop the server, press Ctrl+C in the terminal.

---

## Reproducing the Data Science Pipeline

Run the following commands from the repository root after completing the installation steps.

### Stage 1: Raw Data Validation and Processing

```bash
python src/data_processing/validate_data.py
python src/data_processing/create_master_dataset.py
python src/data_processing/feature_engineering.py
```

### Stage 2: NLP Pipeline

```bash
python src/nlp/clean_comments.py
python src/nlp/sentiment_analysis.py
python src/nlp/relatability_analysis.py
python src/nlp/nlp_video_summary.py
```

### Stage 3: Exploratory and Statistical Analysis

```bash
python src/statistics/eda.py
python src/statistics/statistical_analysis.py
python src/statistics/viral_analysis.py
python src/statistics/viral_visualization.py
```

### Stage 4: Machine Learning

```bash
python src/model/feature_engineering.py
python src/model/prepare_ml_data.py
python src/model/train_baseline.py
python src/model/train_random_forest.py
python src/model/model_comparison.py
python src/model/cross_validation.py
python src/model/final_model.py
```

### Stage 5: Recommendation and Trend Analysis

```bash
python src/model/topic_recommendation.py
python src/model/content_characteristics.py
python src/model/final_recommendation_engine.py
python src/forecasting/trend_analysis.py
python src/model/trend_aware_recommendation.py
```

### Stage 6: Experiment Design

```bash
python src/statistics/ab_testing.py
python src/statistics/ab_testing1.py
```

### Stage 7: Final Dataset Validation

```bash
python src/data_processing/final_project_validation.py
```

These scripts regenerate analytical CSV files and visual reports.

Generated outputs may differ in timestamps or numerical formatting depending on the execution environment and installed dependency versions.

A completely fresh environment has not been independently tested from start to finish.

---

## Project Verification

The project underwent functional testing, source-code inspection, reproducibility checks, and corrective maintenance.

| Verification | Result |
|---|---|
| Dependency conflict check | Passed |
| Required library imports | Passed |
| Python source compilation | Passed |
| Master dataset compatibility | Passed |
| NLP pipeline execution | Passed |
| Statistical analysis | Passed |
| ML model training | Passed |
| Corrected cross-validation | Passed |
| Recommendation pipeline | Passed |
| Trend pipeline | Passed |
| Dataset structural validation | 19/19 passed |
| Local dashboard smoke tests | 8/8 passed |
| MySQL connection | Passed |
| MySQL table verification | 7/7 passed |
| Local dashboard overview rendering | Verified |

### Dashboard Smoke Tests

The Flask test client successfully returned HTTP 200 responses for:

```text
/
/content
/audience
/trends
/recommendations
/api/summary
/static/css/style.css
/static/js/dashboard.js
```

These are functional smoke-test results rather than comprehensive automated test coverage.

### Dataset Validation

```text
Total checked datasets: 19
Passed:                 19
Failed:                  0
```

The validation process checks file availability, CSV readability, non-empty records, and selected expected columns.

It also reports missing cells and duplicate rows. Expected raw-data duplicates and initial-period trend values may therefore remain without causing structural validation failure.

---

## Project Structure

```text
The-Data-Driven-Social-Engagement-Initiative/
|
|-- dashboards/
|   |-- app.py
|   |-- static/
|   |   |-- css/
|   |   |-- js/
|   |-- templates/
|       |-- base.html
|       |-- index.html
|       |-- content.html
|       |-- audience.html
|       |-- trends.html
|       |-- recommendations.html
|
|-- data/
|   |-- raw/
|   |   |-- comments/
|   |   |-- youtube/
|   |   |-- tremds/
|   |   |-- content_series.csv
|   |-- processed/
|
|-- database/
|   |-- sql/
|       |-- social_engagement_db.sql
|
|-- reports/
|   |-- eda/
|   |-- forecasting/
|   |-- statistics/
|   |-- validation/
|   |-- model_comparison.csv
|   |-- cross_validation_comparison.csv
|   |-- model_baseline.txt
|   |-- model_random_forest.txt
|   |-- final_project_report.docx
|
|-- src/
|   |-- data_collection/
|   |-- data_processing/
|   |-- forecasting/
|   |-- model/
|   |-- nlp/
|   |-- statistics/
|
|-- verify_database.py
|-- .gitignore
|-- pyproject.toml
|-- requirements.txt
|-- README.md
```

---

## Important Generated Files

| File | Purpose |
|---|---|
| master_video_dataset.csv | Cleaned master video records |
| video_features.csv | Engineered engagement features |
| clean_comments.csv | Preprocessed comment records |
| sentiment_comments.csv | Comment sentiment results |
| nlp_comments.csv | NLP indicators |
| video_nlp_dataset.csv | Video-level NLP aggregates |
| video_viral_dataset.csv | Historical viral labels |
| ml_features.csv | Machine learning features |
| train_data.csv | Transformed training records |
| test_data.csv | Transformed testing records |
| viral_predictions.csv | Historical model scores |
| topic_performance.csv | Topic-level analytical summaries |
| final_recommendations.csv | Exploratory recommendation reports |
| trend_analysis.csv | Historical trend metrics |
| rising_topics.csv | Preliminary trend indicators |
| trend_aware_recommendations.csv | Combined analytical reports |

These generated datasets are stored in:

```text
data/processed/
```

---

## Security and Responsible Data Use

- Environment credentials are excluded from Git tracking.
- API keys and database passwords should be stored securely.
- The local .env file must not be committed.
- Database credentials are requested interactively by the verification script.
- Public comment data should be reviewed for privacy and permitted redistribution.
- Aggregate NLP indicators must not be treated as individual psychological assessments.
- Historical model scores must not be represented as guaranteed future outcomes.

Previously exposed credentials should be revoked or rotated, even if the credential file has been removed from the current repository version.

---

## Limitations

1. The dataset contains only 196 unique videos.
2. Only 20 records belong to the historical viral class.
3. The models have limited predictive and generalization performance.
4. Historical views depend on factors such as video age and channel size.
5. The percentile-based target is specific to the observed dataset.
6. NLP analysis may not fully capture sarcasm, context, or multilingual expressions.
7. Rule-based textual indicators are not independently validated psychological measures.
8. Trend analysis contains only three observations for one keyword.
9. The recommendation system is heuristic-based.
10. Controlled A/B testing outcomes are not available.
11. The MySQL prototype is not the current dashboard data source.
12. Comprehensive automated testing and fresh-environment verification remain future work.

---

## Future Improvements

- Expand the dataset with more diverse and recent observations.
- Evaluate models using temporal and independently collected test datasets.
- Establish a consistent, time-bounded definition of content performance.
- Improve class-imbalance handling and model calibration.
- Investigate contextual and multilingual NLP models.
- Implement automated pipeline orchestration.
- Add unit and integration test suites.
- Develop more robust data validation.
- Expand historical trend coverage.
- Connect the dashboard to a production-ready relational database.
- Implement model versioning and monitoring.

---

## Skills Demonstrated

This project demonstrates practical experience with:

- End-to-end data science workflows.
- Data collection and preprocessing.
- Exploratory data analysis.
- Feature engineering.
- Natural language processing.
- Statistical analysis.
- Imbalanced classification.
- Cross-validation and model evaluation.
- Relational database design.
- REST API development.
- Dashboard development.
- Git-based version control.
- Debugging and pipeline reproducibility.

---

## Author

**Omkar Satpute**

Electronics and Telecommunication Engineering Student

Interests:

- Data Science
- Machine Learning
- Artificial Intelligence
- Data Analytics
- Applied Statistics
- Python Development

**GitHub:** [omkarsatpute18](https://github.com/omkarsatpute18)

---

## Project Links

- [Source Code](https://github.com/omkarsatpute18/The-Data-Driven-Social-Engagement-Initiative)
- [Interactive Dashboard](https://the-data-driven-social-engagement-i-nine.vercel.app/)

---

## Project Purpose

This project was developed for academic learning, applied data science experimentation, and portfolio demonstration.

Its purpose is to demonstrate a reproducible analytical workflow rather than provide a production-grade social media forecasting or prediction system.

If you find this project useful, consider leaving a star on the repository.
