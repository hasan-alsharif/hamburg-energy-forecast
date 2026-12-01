# Hamburg Energy Forecast

## Question
Can I predict hourly electricity demand in the 50Hertz region
(which includes Hamburg) using weather and time features,
and how much better is a model than a simple baseline?

## Data sources
- **Electricity consumption:** [SMARD](https://www.smard.de) (Bundesnetzagentur)
  - Category: realised electricity consumption (filter ID `410`)
  - Region: 50Hertz control area
  - Resolution: hourly, available from December 2014
  - Access: fetched automatically via SMARD's chart data endpoints (no manual download)
  - Licence: CC BY 4.0
- **Weather:** Open-Meteo Historical Weather API (to be added)

## Planned period
- 2023-01-01 until today
- 2023–2025 for training, 2026 for testing (time-based split)

## Project structure
```
hamburg-energy/
├── data/raw/        # raw downloaded data
├── ingest.py        # fetches all weeks since 2023 from SMARD and saves them as CSV
├── test_smard.py    # first connection test to SMARD
├── fetch_week.py    # fetches one week of hourly data into a pandas DataFrame
├── requirements.txt # libraries needed
└── README.md
```

## How to run
```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python ingest.py
```

## Status
- [x] Project setup and question
- [x] Electricity data source confirmed (SMARD, 50Hertz, hourly)
- [x] Fetch one week of data into a DataFrame
- [x] Fetch all weeks from 2023 and save to `data/raw/`
- [ ] Add weather data
- [ ] Clean and store data
- [ ] Explore (charts)
- [ ] Features, baseline and model

## Findings so far
- ~3 years of hourly data (34,272 hours) fetched; the only missing values are future hours, so the historical data has no gaps
- Within a single week, the busiest hour used about 85% more electricity than the quietest hour