import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad

def f(x):
    return np.sin(x)

def main():
    a = 0
    b = np.pi

    N = 100_000
    x_random = np.random.uniform(a, b, N)
    y_random = f(x_random)

    integral_mc = (b - a) * np.mean(y_random)

    integral_quad, quad_error = quad(f, a, b)

    abs_error = abs(integral_mc - integral_quad)
    rel_error = abs_error / integral_quad * 100

    print("=== Результати інтегрування ===")
    print(f"Метод Монте-Карло: {integral_mc}")
    print(f"SciPy quad:        {integral_quad}")
    print(f"Похибка quad:     {quad_error:e}")
    print(f"Абсолютна похибка: {abs_error}")
    print(f"Відносна похибка:  {rel_error:.6f} %")

    x = np.linspace(-0.5, b + 0.5, 400)
    y = f(x)

    plt.figure()
    plt.plot(x, y, linewidth=2)
    plt.fill_between(np.linspace(a, b), f(np.linspace(a, b)), alpha=0.3)
    plt.axvline(a, linestyle='--')
    plt.axvline(b, linestyle='--')

    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.title("Інтегрування f(x) = sin(x) методом Монте-Карло")
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    main()