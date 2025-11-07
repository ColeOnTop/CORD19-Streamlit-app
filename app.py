import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st
from wordcloud import WordCloud

# -------------------------
# Part 1: Data Loading & Exploration
# -------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("metadata.csv", low_memory=False)
    return df

st.title("CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research papers (metadata.csv)")

df = load_data()

st.subheader("Raw Data Preview")
st.write(df.head())

st.subheader("Dataset Info")
st.write(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")
st.write("Missing values per column:")
st.write(df.isnull().sum())

# -------------------------
# Part 2: Data Cleaning & Preparation
# -------------------------
# Handle missing values: drop rows without publish_time or title
df = df.dropna(subset=["publish_time", "title"])

# Convert publish_time to datetime
df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")

# Extract year
df["year"] = df["publish_time"].dt.year

# Abstract word count
df["abstract_word_count"] = df["abstract"].fillna("").apply(lambda x: len(x.split()))

# -------------------------
# Part 3: Data Analysis & Visualization
# -------------------------

# Publications by year
year_counts = df["year"].value_counts().sort_index()

st.subheader("Publications by Year")
fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values)
ax.set_xlabel("Year")
ax.set_ylabel("Number of Papers")
ax.set_title("Publications Over Time")
st.pyplot(fig)

# Top journals
top_journals = df["journal"].value_counts().head(10)

st.subheader("Top Journals Publishing COVID-19 Research")
fig, ax = plt.subplots()
sns.barplot(x=top_journals.values, y=top_journals.index, ax=ax)
ax.set_xlabel("Number of Papers")
ax.set_ylabel("Journal")
ax.set_title("Top 10 Journals")
st.pyplot(fig)

# Word Cloud of paper titles
st.subheader("Word Cloud of Paper Titles")
text = " ".join(df["title"].dropna().tolist())
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(text)
fig, ax = plt.subplots(figsize=(10, 5))
ax.imshow(wordcloud, interpolation="bilinear")
ax.axis("off")
st.pyplot(fig)

# Distribution by source_x
if "source_x" in df.columns:
    st.subheader("Distribution of Paper Counts by Source")
    source_counts = df["source_x"].value_counts().head(10)
    fig, ax = plt.subplots()
    sns.barplot(x=source_counts.values, y=source_counts.index, ax=ax)
    ax.set_xlabel("Number of Papers")
    ax.set_ylabel("Source")
    ax.set_title("Top 10 Sources")
    st.pyplot(fig)

# -------------------------
# Part 4: Interactivity
# -------------------------

st.subheader("Interactive Exploration")

# Year filter
min_year = int(df["year"].min())
max_year = int(df["year"].max())
year_range = st.slider("Select year range", min_year, max_year, (2020, 2021))

filtered = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]
st.write(f"Filtered dataset: {filtered.shape[0]} papers")
st.write(filtered[["title", "authors", "journal", "year"]].head())

# -------------------------
# Part 5: Reflection Section (Markdown)
# -------------------------

st.subheader("Reflection")
st.markdown("""
### Challenges:
- Large dataset → required filtering and sampling
- Many missing values in metadata
- Dates were not always formatted correctly

### Learnings:
- Practiced data cleaning (handling NaN, parsing dates)
- Learned to generate visualizations (bar charts, word cloud)
- Built an interactive Streamlit app for exploring research data
""")
