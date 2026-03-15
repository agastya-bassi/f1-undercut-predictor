import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
from data import load_races, get_undercut_data

df = load_races()
undercut_df = get_undercut_data(df)

# Color by outcome
colors = ['#2ecc71' if x > 0 else '#e74c3c' if x < -2 else '#f39c12'
          for x in undercut_df['PositionDelta']]

fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.patch.set_facecolor('#1a1a2e')

# Plot 1 - Bubble chart
ax1 = axes[0]
ax1.set_facecolor('#1a1a2e')
scatter = ax1.scatter(
    undercut_df['GapToAhead'],
    undercut_df['TyreLife'],
    c=colors,
    s=abs(undercut_df['PositionDelta']) * 40 + 20,
    alpha=0.7,
    edgecolors='white',
    linewidth=0.5
)
ax1.set_xlabel('Gap to Car Ahead (s)', color='white')
ax1.set_ylabel('Tyre Life (laps)', color='white')
ax1.set_title('Undercut Conditions', color='white', fontsize=13, fontweight='bold')
ax1.tick_params(colors='white')
for spine in ax1.spines.values():
    spine.set_edgecolor('#444')

# Plot 2 - Delta by race
ax2 = axes[1]
ax2.set_facecolor('#1a1a2e')
races = undercut_df['Race'].unique()
race_means = [undercut_df[undercut_df['Race']==r]['PositionDelta'].mean() for r in races]
bar_colors = ['#2ecc71' if x > 0 else '#e74c3c' for x in race_means]
bars = ax2.bar(races, race_means, color=bar_colors, edgecolor='white', linewidth=0.5)
ax2.set_xlabel('Race', color='white')
ax2.set_ylabel('Avg Position Delta', color='white')
ax2.set_title('Undercut Effectiveness by Race', color='white', fontsize=13, fontweight='bold')
ax2.tick_params(colors='white')
ax2.axhline(y=0, color='white', linestyle='--', alpha=0.3)
for spine in ax2.spines.values():
    spine.set_edgecolor('#444')

# Legend
green = mpatches.Patch(color='#2ecc71', label='Gained positions')
yellow = mpatches.Patch(color='#f39c12', label='Neutral')
red = mpatches.Patch(color='#e74c3c', label='Lost positions')
fig.legend(handles=[green, yellow, red], loc='lower center',
           ncol=3, facecolor='#1a1a2e', labelcolor='white',
           fontsize=10, bbox_to_anchor=(0.5, -0.05))

plt.suptitle('F1 Undercut Predictor — 2023 Season Analysis',
             color='white', fontsize=15, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('undercut_analysis.png', dpi=150, bbox_inches='tight',
            facecolor='#1a1a2e')
print("Saved undercut_analysis.png")