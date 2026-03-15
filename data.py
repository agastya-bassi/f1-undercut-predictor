import fastf1
import pandas as pd

def load_races():
    races = [
        (2023, 'Monza', 'R'),
        (2023, 'Bahrain', 'R'),
        (2023, 'Spain', 'R'),
        (2023, 'Hungary', 'R'),
        (2023, 'Australia', 'R'),
    ]

    all_data = []
    for year, race, session_type in races:
        try:
            s = fastf1.get_session(year, race, session_type)
            s.load()
            laps = s.laps.copy()
            laps['Race'] = race
            all_data.append(laps)
            print(f"Loaded {race}")
        except Exception as e:
            print(f"Failed {race}: {e}")

    return pd.concat(all_data, ignore_index=True)

def add_gap_to_ahead(df):
    df = df.copy()
    df['LapTimeSeconds'] = df['LapTime'].dt.total_seconds()

    gaps = []
    for race in df['Race'].unique():
        race_df = df[df['Race'] == race]
        for lap in race_df['LapNumber'].unique():
            lap_df = race_df[race_df['LapNumber'] == lap].sort_values('Position')
            lap_df = lap_df.copy()
            lap_df['GapToAhead'] = lap_df['LapTimeSeconds'].diff()
            gaps.append(lap_df)

    return pd.concat(gaps, ignore_index=True)

def get_undercut_data(df):
    gap_df = add_gap_to_ahead(df)
    results = []

    for race in df['Race'].unique():
        race_df = df[df['Race'] == race]
        pit_laps = race_df[race_df['PitInTime'].notna()]

        for _, pit_row in pit_laps.iterrows():
            driver = pit_row['Driver']
            pit_lap = pit_row['LapNumber']
            driver_laps = race_df[race_df['Driver'] == driver]

            pre_pit = driver_laps[driver_laps['LapNumber'] == pit_lap]
            post_pit = driver_laps[driver_laps['LapNumber'] == pit_lap + 3]

            if len(pre_pit) == 0 or len(post_pit) == 0:
                continue

            driver_gap = gap_df[
                (gap_df['Driver'] == driver) &
                (gap_df['LapNumber'] == pit_lap) &
                (gap_df['Race'] == race)
            ]['GapToAhead'].values

            gap = driver_gap[0] if len(driver_gap) > 0 else None

            results.append({
                'Race': race,
                'Driver': driver,
                'PitLap': pit_lap,
                'TyreLife': pit_row['TyreLife'],
                'Compound': pit_row['Compound'],
                'PrePitPosition': pre_pit['Position'].values[0],
                'PostPitPosition': post_pit['Position'].values[0],
                'PositionDelta': pre_pit['Position'].values[0] - post_pit['Position'].values[0],
                'GapToAhead': gap
            })

    return pd.DataFrame(results)