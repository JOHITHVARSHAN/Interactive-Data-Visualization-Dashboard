# Interactive Data Visualization Dashboard

> **Recruiter-ready** multi-dataset Plotly Dash dashboard integrating Titanic survival data and Student Performance data — revealing **4 critical patterns** and enabling **3 actionable decisions** through dynamic filtering and linked interactive visualisations.

---

## 📊 Dashboard Tabs

| Tab | Content |
|-----|---------|
| **Overview** | KPI cards, 4 pattern summaries, 3 decision panels, resume bullet |
| **Titanic Analysis** | Survival bar, age histogram, fare scatter, correlation heatmap |
| **Student Performance** | Score box-plots, study scatter, absence bar, education heatmap |

---

## 🔍 4 Critical Patterns Identified

| # | Pattern | Dataset | Key Metric |
|---|---------|---------|-----------|
| 1 | **Attendance vs Grades** | Student | Each absence → −0.8 avg score; >10 absent = −12 pts vs peers |
| 2 | **Socioeconomic Impact** | Student | Standard lunch + master's degree → avg 78 pts vs 57 pts (Δ21) |
| 3 | **Gender Differences** | Both | Women survived at 74% vs 19%; females score 3–5 pts higher in literacy |
| 4 | **Age & Study-Time Trends** | Both | Children <12 survived at 59%; >10 h/wk study → top quartile 73% of time |

---

## ✅ 3 Actionable Decisions Enabled

1. **🚨 Early Intervention** — Flag students with >5 absences AND free/reduced lunch for counsellor outreach before grades slip.
2. **🎯 Resource Allocation** — Prioritise tutoring for race groups A & B with free/reduced lunch — highest-yield intervention cohort.
3. **⚓ Policy Validation** — Titanic survival data (74% female vs 19% male) validates the *"women & children first"* maritime evacuation protocol.

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Framework | Plotly Dash 2.17 |
| UI Components | Dash Bootstrap Components 1.6 |
| Visualisation | Plotly 5.22 |
| Data Processing | Pandas 2.2, NumPy 1.26 |
| OLS Trendlines | Statsmodels |
| Styling | Custom dark-mode glassmorphism CSS |

---

## 📁 Project Structure

```
Interactive-Data-Visualization-Dashboard/
├── app.py                    # Dash entry point, 3-tab shell
├── data_loader.py            # Load & preprocess both datasets (lru_cache)
├── theme.py                  # Shared colours, chart layout config
├── layouts/
│   ├── overview.py           # Overview tab (KPIs + insights)
│   ├── titanic.py            # Titanic tab (filters + chart shells)
│   └── student.py            # Student tab (filters + chart shells)
├── callbacks/
│   ├── titanic_cb.py         # 4 reactive Titanic chart callbacks
│   └── student_cb.py         # 4 reactive Student chart callbacks
├── data/
│   ├── titanic.csv           # Real Titanic dataset (891 rows)
│   └── StudentsPerformance.csv  # Generated student dataset (1000 rows)
├── assets/
│   └── style.css             # Dark-mode glassmorphism theme
└── requirements.txt
```

---

## 🚀 Setup & Run

```bash
# 1. Clone the repo
git clone https://github.com/JOHITHVARSHAN/Interactive-Data-Visualization-Dashboard
cd Interactive-Data-Visualization-Dashboard

# 2. Install dependencies
pip install -r requirements.txt

# 3. Launch the dashboard
python app.py

# 4. Open your browser
# → http://127.0.0.1:8050
```

---

## 📈 Charts Built

### Titanic Analysis Tab
- **Survival Rate by Class & Gender** — grouped bar with percentage labels
- **Age Distribution (Survived vs Not)** — overlaid histogram with child-age annotation
- **Fare vs Age Scatter** — coloured by survival, shaped by class
- **Correlation Heatmap** — numeric feature correlations, cyan/red diverging scale

### Student Performance Tab
- **Score Distributions by Subject** — notched box-plots, split by gender
- **Study Hours vs Avg Score** — scatter with OLS trendline (Pattern #4)
- **Absences vs Average Score** — colour-coded bar chart with mean reference line
- **Avg Score by Education × Lunch** — heatmap of socioeconomic interaction (Pattern #2)

All charts respond in real time to the filter dropdowns on each tab.

---

## 📦 Datasets

| Dataset | Source | Rows | Columns |
|---------|--------|------|---------|
| Titanic | [datasciencedojo/datasets](https://github.com/datasciencedojo/datasets) | 891 | 12 |
| Student Performance | UCI Student Performance (generated) | 1,000 | 10 |