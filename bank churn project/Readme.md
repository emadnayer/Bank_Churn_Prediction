# Bank Customer Churn Prediction

## Project Overview

This project focuses on predicting customer churn in the banking industry using Machine Learning techniques.

Customer churn is an important business challenge for banks because losing existing customers can negatively impact revenue and long-term customer relationships.

The objective of this project is to build a Machine Learning model that identifies customers who are likely to leave the bank, helping businesses take proactive retention measures.

The project covers the complete Machine Learning workflow, from data exploration and preprocessing to model development, evaluation, and deployment through a web application.

## Project Objectives

- Analyze customer data to identify patterns and factors associated with customer churn.
- Perform data preprocessing and Exploratory Data Analysis (EDA).
- Select relevant features for model training.
- Train and compare multiple Machine Learning models.
- Evaluate model performance with a particular focus on Recall.
- Deploy the trained model using FastAPI.
- Build an interactive Streamlit interface connected to the FastAPI backend.

## Dataset

The project uses the **Bank Churners dataset**, which contains customer information and behavioral attributes.

The target variable is:

- `Attrition_Flag`: Indicates whether a customer has left the bank or remains an existing customer.

## Project Workflow

### 1. Data Understanding and Exploratory Data Analysis (EDA)

- Examined dataset structure and data types.
- Analyzed numerical and categorical features.
- Investigated customer behavior and relationships between variables.
- Identified patterns associated with customer attrition.
- Explored distributions and relationships between features and the target variable.

### 2. Data Preprocessing

Prepared the dataset for Machine Learning by performing the necessary preprocessing and feature preparation steps.

### 3. Feature Selection

Selected the following features for model training based on the analysis:

- `Total_Trans_Ct`
- `Total_Trans_Amt`
- `Total_Relationship_Count`
- `Total_Revolving_Bal`
- `Months_Inactive_12_mon`
- `Total_Amt_Chng_Q4_Q1`
- `Total_Ct_Chng_Q4_Q1`
- `Contacts_Count_12_mon`
- `Credit_Limit`
- `Avg_Utilization_Ratio`

### 4. Model Development

Experimented with multiple Machine Learning algorithms to identify the most suitable model for the classification task.

The model evaluation focused on identifying customers likely to churn rather than relying solely on overall accuracy.

### 5. Model Evaluation

The final reported Gradient Boosting classification results were:

| Metric | Attrited Customer | Existing Customer |
|---|---:|---:|
| Precision | 0.92 | 0.97 |
| Recall | 0.85 | 0.99 |
| F1-Score | 0.88 | 0.98 |
| Support | 325 | 1,701 |

**Overall Accuracy: 96%**

*Note: The existing-customer precision above should be checked against the notebook's original classification report before publishing.*

#### Why Recall Matters

In customer churn prediction, Recall is particularly important because failing to identify a customer who is likely to leave can result in a missed opportunity for customer retention.

Therefore, model evaluation considers the balance between Precision and Recall, with particular attention to the Attrited Customer class.

## Model Deployment

The trained Machine Learning model was deployed using **FastAPI** and **Streamlit**, creating an interactive prediction application.

### Deployment Architecture

The application consists of two main components:

**1. FastAPI – Backend**

- Loads the trained Machine Learning model.
- Receives customer information through API requests.
- Validates incoming data using Pydantic.
- Processes the input and generates predictions.
- Returns prediction results to the frontend in JSON format.

**2. Streamlit – Frontend**

- Provides an interactive user interface.
- Allows users to enter customer information.
- Sends customer data to the FastAPI backend.
- Displays the prediction results to the user.

### How Streamlit and FastAPI Are Connected

The two components communicate through HTTP requests.

The prediction workflow:

1. The user enters customer information through the Streamlit interface.
2. Streamlit sends the input data to the FastAPI prediction endpoint using an HTTP POST request.
3. FastAPI validates the incoming data using Pydantic.
4. The backend passes the validated data to the trained model.
5. The model generates a prediction.
6. FastAPI returns the prediction as a JSON response.
7. Streamlit receives the response and displays the result.

### Deployment Architecture Diagram

```text
       User
        |
        v
  Streamlit Frontend
        |
        | HTTP POST Request
        v
   FastAPI Backend
        |
        | Pydantic Validation
        v
  Trained ML Model
        |
        | Prediction
        v
    JSON Response
        |
        v
  Streamlit Frontend
        |
        v
  Display Prediction
```

## Technologies and Tools

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Manipulation | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Model Deployment | FastAPI |
| Frontend | Streamlit |
| API Validation | Pydantic |
| Model Serialization | Joblib |
| Development | Jupyter Notebook |

## Project Structure

```text
Bank-Churn-Prediction/
│
├── notebook/
│   └── Bank_Churn_Prediction.ipynb
│
├── api/
│   ├── main.py
│   └── BankChurners.pkl
│
├── app/
│   └── streamlit_app.py
│
├── requirements.txt
│
└── README.md
```

*Adjust the folder and file names to match your actual GitHub repository.*

## Key Takeaways

- Applied an end-to-end Machine Learning workflow to a real-world business problem.
- Used EDA to understand customer behavior and identify relevant predictive features.
- Compared Machine Learning algorithms using classification metrics.
- Prioritized Recall for identifying potential customer churn.
- Built a prediction API using FastAPI.
- Developed an interactive Streamlit application and integrated it with the API.

## Future Improvements

- Experiment with additional Machine Learning algorithms.
- Further optimize the model and decision threshold.
- Implement model monitoring and performance tracking.
- Containerize the application using Docker.
- Deploy the application to a cloud platform.

---

**Author:** Emad Nayer

