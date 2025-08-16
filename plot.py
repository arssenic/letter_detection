import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# === CONFIGURATION ===
positions_csv = "mouse_positions.csv"
start_row = 8900  # inclusive
end_row = 9978   # exclusive
refresh_interval = 10000  # milliseconds

plt.ion()
plt.style.use('fivethirtyeight')

# Initial empty plot
plt.plot([], [], label='Mouse Path')

def animate(i):
    # Load latest position data
    data = pd.read_csv(positions_csv)

    # Filter the chosen range
    if end_row > len(data):
        max_row = len(data)
    else:
        max_row = end_row

    df_slice = data.iloc[start_row:max_row]

    pos_x = df_slice['pos_x']
    pos_y = df_slice['pos_y']

    ax = plt.gca()
    line, = ax.lines  # single plotted line

    # Update data
    line.set_data(pos_x, -pos_y)

    # Dynamically adjust limits
    ax.set_xlim(pos_x.min() - 5, pos_x.max() + 5)
    ax.set_ylim(-pos_y.max() - 5, -pos_y.min() + 5)

while True:
    ani = FuncAnimation(plt.gcf(), animate, interval=refresh_interval)
    plt.legend()
    plt.tight_layout()
    plt.pause(refresh_interval / 1000)
