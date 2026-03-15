from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
from data import load_races, get_undercut_data
import pandas as pd

df = load_races()
undercut_df = get_undercut_data(df)

# Clean data
model_df = undercut_df.dropna()
model_df = pd.get_dummies(model_df, columns=['Compound', 'Race'])

features = [c for c in model_df.columns if c not in ['Driver', 'PositionDelta', 'PostPitPosition']]
X = model_df[features]
y = model_df['PositionDelta']

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate
preds = model.predict(X_test)
mae = mean_absolute_error(y_test, preds)
print(f"Mean Absolute Error: {mae:.2f} positions")

# Feature importance
importances = pd.Series(model.feature_importances_, index=features).sort_values(ascending=False)
print("\nTop features:")
print(importances.head(8).to_string())