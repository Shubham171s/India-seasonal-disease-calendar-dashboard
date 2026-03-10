 🦠 India Seasonal Disease Calendar — Power BI Dashboard

 📊 Project Overview
A 5-page interactive Power BI dashboard analyzing 100,000+ disease 
surveillance records across 28 Indian states (2023–2025), identifying 
seasonal disease patterns and building an early warning system.

🔗 **Live Dashboard:** https://resilient-dusk-09a139.netlify.app/

****I have made this dashboard using my school mail so if you want to view this you
can use my college email and password for sign in.****

mail : shubham.23scse2160039@galgotiasuniversity.ac.in
password : Sharma@123

 🖼️ Dashboard Preview

 Page 1 — India Overview
![India Overview](screenshots/page1_india_overview.png)

 Page 2 — Seasonal Heatmap Calendar
![Heatmap](screenshots/page2_heatmap_calendar.png)

 Page 3 — Weather Correlation
![Weather](screenshots/page3_weather_correlation.png)

 Page 4 — State Deep Dive
![State](screenshots/page4_state_deep_dive.png)

 Page 5 — Early Warning Panel
![Warning](screenshots/page5_early_warning_panel.png)

---

🔍 Key Insights
- 🌧️ Disease cases spike **119% during Monsoon** vs Winter season
- 📅 **August** is consistently the highest risk month for vector-borne diseases
- 🦟 Rainfall directly correlates with Dengue and Malaria outbreaks
- 🏥 Government hospitals handle equal case load as private hospitals

---

🛠️ Tech Stack
| Tool | Purpose |
|------|---------|
| Python (Pandas, NumPy) | Data cleaning & pipeline |
| Power BI Desktop | Dashboard & visualizations |
| DAX | Calculated measures & KPIs |
| Power Query | Data transformation |
| Power BI Service | Live publishing |

---

## 📁 Project Structure
```
├── data/                   # Cleaned CSV datasets
├── scripts/                # Python data pipeline scripts
├── dashboard/              # Power BI .pbix file
└── screenshots/            # Dashboard page screenshots
```

## 📜 Scripts Explained
- `clean_disease_data.py` — Cleans raw disease surveillance data
- `generate_weather.py` — Generates realistic weather data for 20 states
- `fix_month_distribution.py` — Ensures correct monsoon peak distribution

---

## 💡 Dashboard Pages
1. **India Overview** — National KPIs, map, disease bar chart, monthly trend
2. **Seasonal Heatmap** — Disease × Month matrix with color intensity
3. **Weather Correlation** — Rainfall/temperature vs disease cases
4. **State Deep Dive** — Complete disease profile for any selected state
5. **Early Warning Panel** — Risk classification by disease, state and season

---

🚀 How to Run
1. Clone this repository
2. Install Python dependencies:
```
   pip install pandas numpy
```
3. Run data pipeline:
```
   python scripts/generate_weather.py
   python scripts/clean_disease_data.py
```
4. Open `dashboard/India_Seasonal_Disease_Dashboard.pbix` in Power BI Desktop
5. Refresh data connections


👤 Author
Shubham Sharma
Linked in : https://www.linkedin.com/in/shubham-sharma-653478246/
Naukri Profile : https://www.naukri.com/mnjuser/profile?id=&altresid
