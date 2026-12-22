# Mumbai Ambulance Access: Peak vs Midnight

> **How much of Mumbai can reach a major 24/7 hospital within 15 minutes at both peak rush hour and midnight?**

## Key Result
- **15 / 24 sampled neighborhoods (62.5%)** stay within **15 minutes** at *both* peak hour and midnight.
- **24 qualifying routes** across **13 major public and private hospitals** (out of 312 total neighborhood–hospital pairs).

## How It Works
1. **Sampling the city (`origins.csv`):** Selected 24 representative neighborhoods across South Mumbai, Central Mumbai, Western Suburbs, and Eastern Suburbs.
2. **Major hospitals (`hospitals.csv`):** Mapped 13 major 24/7 hospitals using verified GPS coordinates (including KEM, Sion, Nair, JJ, Cooper, Lilavati, Kokilaben, P. D. Hinduja, Nanavati, Breach Candy, Jaslok, Hiranandani Powai, and Fortis Mulund).
3. **Route analysis (`analysis.py`):** Loaded `travel_times.csv` in pandas, filtered routes `<= 15 min` at both peak and midnight, sorted fastest-to-slowest, and used `.nunique()` to prevent double-counting neighborhoods with multiple nearby hospitals.
4. **Interactive dashboard (`app.py`):** Built a centered, dark-mode Streamlit dashboard with KPI cards, a zone filter, a horizontal bar chart, and a sortable route table.

## Project Structure
```text
mumbai-ambulance-project/
├── analysis.py          # Core pandas filtering, sorting, and counting logic
├── app.py               # Interactive Streamlit dashboard
├── origins.csv          # 24 sampled Mumbai neighborhood coordinates
├── hospitals.csv        # 13 major 24/7 hospital coordinates
├── travel_times.csv     # 312 origin–hospital pairs with peak & midnight estimates
└── requirements.txt     # Python dependencies (pandas, streamlit)
```

## Limitations & Transparency
- **Modeled travel times:** Hospital coordinates are real, while road distances (`1.28–1.42×` straight-line factor) and peak/midnight times are modeled estimates created for learning and analysis—not live routing API data.
- **One-way transport only:** Times represent travel from the neighborhood center to the hospital and do not include dispatch time or ambulance travel to the incident spot.
- **Sampling resolution:** One center pin represents each neighborhood; edges of larger suburbs can differ by a few minutes.
- **AI disclosure:** I wrote the core pandas filtering and sorting logic myself in `analysis.py`, with AI assistance for preparing the modeled CSV dataset and polishing the Streamlit dashboard UI.

## How to Run Locally
```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```



