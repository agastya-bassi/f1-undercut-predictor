from data import load_races, get_undercut_data
import matplotlib.pyplot as plt

df = load_races()
undercut_df = get_undercut_data(df)

print(undercut_df.to_string())

# Position chart for top drivers
for driver, color in [('VER', 'blue'), ('SAI', 'red'), ('LEC', 'orange'), ('PER', 'yellow')]:
    d = df[df['Race'] == 'Monza']
    d = d[d['Driver'] == driver]
    plt.plot(d['LapNumber'], d['Position'], label=driver, color=color)

plt.gca().invert_yaxis()
plt.xlabel('Lap')
plt.ylabel('Position')
plt.title('Monza 2023 - Position by Lap')
plt.legend()
plt.savefig('monza_positions.png')
plt.close()
print("Chart saved.")