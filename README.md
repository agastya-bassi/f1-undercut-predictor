# F1 Undercut Predictor

A machine learning model that predicts whether an undercut pit stop strategy will succeed in Formula 1, trained on 200+ pit stop events across 5 races from the 2023 season.

## What is an Undercut?
When a driver pits earlier than a rival to gain track position on fresher tyres. Timing it wrong means losing positions. Timing it right means gaining them.

## How it Works
- Pulls real race data using the FastF1 API
- Engineers a target variable: position delta 3 laps after pitting
- Trains a Random Forest Regressor to predict that delta before the pit happens

## Key Findings
- **Australia 2023** was the most undercut-friendly race — front-left tyre graining made fresh tyre pace delta unusually high
- **Monza 2023** was the worst — everyone pitted in the same 3 lap window, nobody gained
- **Gap to car ahead** was the 2nd most important feature (23% importance) — the closer you are, the more the undercut is worth attempting
- Caught and removed a data leakage issue early (PostPitPosition) — honest MAE: 1.62 positions

## Features Used
- Gap to car ahead (seconds)
- Tyre compound & age
- Pre-pit track position
- Pit lap number

## Stack
Python · FastF1 · Pandas · Scikit-learn · Matplotlib

## Project Structure
```
data.py      # Data loading and feature engineering
model.py     # Random Forest training and evaluation  
viz.py       # Visualizations
main.py      # Exploration and charts
```

## Results
![Undercut Analysis](undercut_analysis.png)