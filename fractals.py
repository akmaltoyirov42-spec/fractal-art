"""
generate fractal art (mandelbrot + julia sets) with numpy and matplotlib.
run this file to save the images into images/.
"""
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

IMG = Path(__file__).parent / "images"
IMG.mkdir(exist_ok=True)


def mandelbrot(h=800, w=1000, max_iter=100):
    """the classic mandelbrot set. returns how fast each point escaped."""
    x = np.linspace(-2.5, 1.0, w)
    y = np.linspace(-1.25, 1.25, h)
    X, Y = np.meshgrid(x, y)
    C = X + 1j * Y
    Z = np.zeros_like(C)
    escaped_at = np.zeros(C.shape, int)
    for i in range(max_iter):
        still_in = np.abs(Z) <= 2
        Z[still_in] = Z[still_in] ** 2 + C[still_in]
        escaped_at[still_in & (np.abs(Z) > 2)] = i
    return escaped_at


def julia(c, h=800, w=1000, max_iter=200):
    """a julia set for a given complex constant c. different c = different shape."""
    x = np.linspace(-1.7, 1.7, w)
    y = np.linspace(-1.3, 1.3, h)
    X, Y = np.meshgrid(x, y)
    Z = X + 1j * Y
    escaped_at = np.zeros(Z.shape, int)
    for i in range(max_iter):
        still_in = np.abs(Z) <= 2
        Z[still_in] = Z[still_in] ** 2 + c
        escaped_at[still_in & (np.abs(Z) > 2)] = i
    return escaped_at


def save(data, name, cmap):
    plt.figure(figsize=(10, 8))
    plt.imshow(data, cmap=cmap)
    plt.axis('off')
    plt.tight_layout(pad=0)
    plt.savefig(IMG / f"{name}.png", dpi=90, bbox_inches='tight', pad_inches=0)
    plt.close()
    print(f"saved {name}.png")


if __name__ == "__main__":
    save(mandelbrot(), "mandelbrot", "twilight_shifted")
    save(julia(-0.7 + 0.27015j), "julia_1", "magma")
    save(julia(-0.4 + 0.6j), "julia_2", "viridis")
    print("done - check the images/ folder")
