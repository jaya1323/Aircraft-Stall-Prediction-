import matplotlib.pyplot as plt

def plot_data(df):
    plt.scatter(df['speed'], df['angle_of_attack'], c=df['stall'])
    plt.xlabel("Speed")
    plt.ylabel("Angle of Attack")
    plt.title("Flight Data")

    plt.savefig("flight_plot.png")
    print("Plot saved as flight_plot.png")
