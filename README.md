# CORD-19 Data Explorer

A simple data analysis and interactive web app built with **Python** and **Streamlit** to explore the CORD-19 research dataset. This project demonstrates data loading, cleaning, visualization, and interactive presentation.

---

## 📌 Project Overview

This assignment guides you through:

* Loading and exploring the CORD-19 `metadata.csv` dataset
* Cleaning and preparing the data
* Performing basic analysis
* Creating meaningful visualizations
* Building an interactive Streamlit app
* Reflecting on challenges and learnings

---

## ⚙️ Tools & Requirements

* Python 3.7+
* pandas
* matplotlib
* seaborn
* wordcloud
* streamlit

Install dependencies:

```bash
pip install pandas matplotlib seaborn wordcloud streamlit
```

---

## 📂 Repository Structure

```
Frameworks_Assignment/
├── app.py              # Streamlit application script
├── README.md           # Project documentation
├── requirements.txt    # Package list
└── data/
    └── metadata.csv    # Dataset (downloaded from Kaggle)
```

---

## ▶️ Running the App

1. Clone this repository:

   ```bash
   git clone <your_repo_url>
   cd Frameworks_Assignment
   ```
2. Make sure you have `metadata.csv` inside the `data/` folder.
3. Run the app:

   ```bash
   streamlit run app.py
   ```
4. Open the provided local URL in your browser.

---

## 📊 Features

* **Data Preview**: View the first rows and missing values
* **Publications by Year**: Bar chart showing research output trends
* **Top Journals**: Horizontal bar chart of top publishers
* **Word Cloud**: Most frequent words in paper titles
* **Sources Distribution**: Papers grouped by source
* **Interactive Filtering**: Select year ranges to filter results

---

## 📝 Reflection

### Challenges:

* Handling missing and inconsistent metadata
* Large dataset required focusing on relevant columns

### Learnings:

* Hands-on practice with pandas for cleaning and transformation
* Experience building visualizations with matplotlib and seaborn
* Created an interactive app with Streamlit for easy data exploration

---

## 📑 References

* [CORD-19 Dataset on Kaggle](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge)
* [Streamlit Documentation](https://docs.streamlit.io/)
* [pandas Documentation](https://pandas.pydata.org/docs/)

---
