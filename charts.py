import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns

SUBJECTS = ["math_score","reading_score","writing_score"]
sns.set_theme(style="whitegrid", palette="Set2")

def show(fig):
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

def render_all_charts(df):
    st.header("📊 Required Visualizations (10 Charts)")
    # 1 Pie
    st.subheader("1. Pie Chart — Performance bands")
    counts = df["performance_band"].astype(str).value_counts()
    fig, ax = plt.subplots(figsize=(6,4))
    ax.pie(counts.values, labels=counts.index, autopct="%1.1f%%", startangle=90)
    ax.set_title("Share of Students by Performance Band")
    show(fig)

    # 2 Histogram
    st.subheader("2. Histogram — Average score distribution")
    fig, ax = plt.subplots(figsize=(8,4))
    sns.histplot(data=df, x="average_score", bins=20, kde=True, ax=ax)
    ax.set(title="Distribution of Average Scores", xlabel="Average score", ylabel="Student count")
    show(fig)

    # 3 Line
    st.subheader("3. Line Chart — Average score by parental education")
    order = ["some high school","high school","some college","associate's degree","bachelor's degree","master's degree"]
    d = df.groupby("parental_education", observed=False)[SUBJECTS].mean().reindex(order).dropna()
    fig, ax = plt.subplots(figsize=(8,4))
    d.plot(marker="o", ax=ax)
    ax.set(title="Subject Scores by Parental Education", xlabel="Parental education", ylabel="Average score")
    ax.tick_params(axis="x", rotation=25)
    show(fig)

    # 4 Bar
    st.subheader("4. Bar Chart — Average score by gender")
    d = df.groupby("gender")["average_score"].mean().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(7,4))
    sns.barplot(x=d.index, y=d.values, ax=ax)
    ax.set(title="Average Score by Gender", xlabel="Gender", ylabel="Average score")
    show(fig)

    # 5 Scatter
    st.subheader("5. Scatter Plot — Math vs Reading")
    fig, ax = plt.subplots(figsize=(7,4))
    sns.scatterplot(data=df, x="math_score", y="reading_score", hue="gender", alpha=.65, ax=ax)
    ax.set(title="Relationship Between Math and Reading Scores")
    show(fig)

    # 6 Box
    st.subheader("6. Box Plot — Subject score spread")
    long = df[SUBJECTS].melt(var_name="subject", value_name="score")
    long["subject"] = long["subject"].str.replace("_score","").str.title()
    fig, ax = plt.subplots(figsize=(7,4))
    sns.boxplot(data=long, x="subject", y="score", ax=ax)
    ax.set(title="Spread, Median and Outliers by Subject")
    show(fig)

    # 7 Heatmap
    st.subheader("7. Heatmap — Numeric correlation")
    fig, ax = plt.subplots(figsize=(6,4))
    sns.heatmap(df[SUBJECTS+["total_score","average_score"]].corr(), annot=True, cmap="coolwarm", fmt=".2f", ax=ax)
    ax.set_title("Correlation Matrix")
    show(fig)

    # 8 Area
    st.subheader("8. Area Chart — Average subject scores by group")
    d = df.groupby("race")[SUBJECTS].mean()
    d.columns = ["Math","Reading","Writing"]
    fig, ax = plt.subplots(figsize=(8,4))
    d.plot.area(alpha=.65, ax=ax)
    ax.set(title="Cumulative Subject Averages by Group", xlabel="Group", ylabel="Average score")
    show(fig)

    # 9 Count
    st.subheader("9. Count Plot — Students by test preparation")
    fig, ax = plt.subplots(figsize=(7,4))
    sns.countplot(data=df, x="test_preparation_course", hue="gender", ax=ax)
    ax.set(title="Student Count by Test Preparation", xlabel="Test preparation", ylabel="Count")
    show(fig)

    # 10 Violin
    st.subheader("10. Violin Plot — Average score distribution by gender")
    fig, ax = plt.subplots(figsize=(7,4))
    sns.violinplot(data=df, x="gender", y="average_score", inner="quartile", ax=ax)
    ax.set(title="Average Score Density by Gender", xlabel="Gender", ylabel="Average score")
    show(fig)
