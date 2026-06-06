from pathlib import Path
import csv

import matplotlib

matplotlib.use('TkAgg')  # 添加这两行代码

import matplotlib.pyplot as plt

path = Path('weather_data/sitka_weather_2021_simple.csv')
lines = path.read_text().splitlines()
# print(f"{lines}\n***************")
reader = csv.reader(lines)
# print(reader)
header_row = next(reader)
print(header_row)

# Extract dates and high temperatures.
highs = []
for row in reader:
    high = int(row[4])
    highs.append(high)
print(highs)
# Plot the high temperatures.
plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.plot(highs, color='red')

# Format plot.
ax.set_title("Daily High Temperatures, 2021", fontsize=24)
ax.set_xlabel('', fontsize=16)
ax.set_ylabel("Temperature (F)", fontsize=16)
ax.tick_params(labelsize=16)

plt.show()
