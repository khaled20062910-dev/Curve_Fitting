import numpy as np

x = np.array([0.5, 1.0, 1.5, 2.0, 2.5, 3.0])
y = np.array([0.31, 0.82, 1.29, 1.85, 2.51, 3.02])
n = len(x)

sum_x  = np.sum(x)
sum_y  = np.sum(y)
sum_xy = np.sum(x * y)
sum_x2 = np.sum(x ** 2)

b = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x ** 2)
a = (sum_y - b * sum_x) / n

x_target = 3.1
y_target = a + b * x_target
y_pred   = a + b * x
rmse     = np.sqrt(np.mean((y - y_pred) ** 2))

print(f"Equation: y = {a:.3f} + {b:.3f}x")
print(f"y({x_target}) = {y_target:.4f}")
print(f"RMSE = {rmse:.6f}")