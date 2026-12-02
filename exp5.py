import numpy as np

sensor_data = np.array([24.5, 25.1, 26.3, 27.0, 28.2,
                        29.1, 27.8, 26.5, 25.7, 30.2])

print("Sensor Data:", sensor_data)
print(f"Mean      : {np.mean(sensor_data):.2f}")
print(f"Median    : {np.median(sensor_data):.2f}")
print(f"Minimum   : {np.min(sensor_data):.2f}")
print(f"Maximum   : {np.max(sensor_data):.2f}")
print(f"Std. Dev. : {np.std(sensor_data):.2f}")

threshold = 28.0
high_values = sensor_data[sensor_data > threshold]
print(f"Values above {threshold}: {high_values}")
