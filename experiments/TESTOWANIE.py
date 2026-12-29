import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime, timedelta

# Define the tasks and their durations
tasks = ['Przygotowanie terenu', 'Wylanie fundamentów', 'Budowa ścian', 'Montaż dachu', 'Instalacja elektryczna', 'Wykończenie wnętrz']
start_dates = [datetime(2025, 3, 1), datetime(2025, 3, 15), datetime(2025, 3, 22), datetime(2025, 4, 1), datetime(2025, 4, 11), datetime(2025, 4, 16)]
durations = [14, 7, 10, 10, 5, 15]

# Calculate end dates
end_dates = [start + timedelta(days=duration) for start, duration in zip(start_dates, durations)]

# Plot
fig, ax = plt.subplots(figsize=(10, 6))

for i, (task, start, end) in enumerate(zip(tasks, start_dates, end_dates)):
    ax.barh(task, (end - start).days, left=start, height=0.5, color='skyblue')

# Formatting the x-axis
ax.xaxis.set_major_locator(mdates.WeekdayLocator(interval=1))
ax.xaxis.set_major_formatter(mdates.DateFormatter('%d-%m'))
plt.xticks(rotation=45)

# Adding labels and title
plt.xlabel('Data')
plt.title('Wykres Gantta - Budowa domu')
plt.tight_layout()

plt.show()
