import numpy as np
import matplotlib.pyplot as plt

# 1. Generate 100 evenly spaced values between -10 and 10
x = np.linspace(0, 10, 50)

# 2. Calculate the corresponding y values (y = x^2)
# y = x ** 2

# # 3. Create the plot
# plt.figure(figsize=(8, 6))
# plt.plot(x, y, label="$y = x^2$", color="blue", linewidth=2)

# # 4. Add details to the graph
# plt.title("Plot of $y = x^2$ Using NumPy & Matplotlib")
# plt.xlabel("x-axis")
# plt.ylabel("y-axis")
# plt.grid(True, linestyle="--", alpha=0.6)
# plt.legend()

# # 5. Display the visualization
# plt.show()

y = x ** 3

# 3. Create the plot
# plt.figure(figsize=(10, 8))
# plt.plot(x, y, label="$y = x^3$", color="blue", linewidth=2)

# # 4. Add details to the graph
# plt.title("Plot of $y = x^3$ Using NumPy & Matplotlib")
# plt.xlabel("x-axis")
# plt.ylabel("y-axis")
# plt.grid(True, linestyle="--", alpha=0.6)
# plt.legend()

# # 5. Display the visualization
# plt.show()

# 1. Generate 1,000 random numbers from a standard normal distribution
data = np.random.randn(1000)

# 2. Create the histogram
plt.figure(figsize=(8, 6))
plt.hist(data, bins=30, edgecolor="black", color="skyblue", alpha=0.7)

# 3. Add details to the graph
plt.title("Histogram of 1,000 Random Numbers (Normal Distribution)")
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.grid(axis="y", linestyle="--", alpha=0.6)

# 4. Display the visualization
plt.show()