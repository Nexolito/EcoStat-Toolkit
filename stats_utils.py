import math

def mean(values):
    """Return the arithmetic mean of a list of numbers."""
    if not values:
        raise ValueError("Input list cannot be empty.")
    return sum(values) / len(values)

def variance(values, sample=True):
    """Return the variance (sample by default, or population)."""
    n = len(values)
    if n < 2 and sample:
        raise ValueError("At least two values are required for sample variance.")
    m = mean(values)
    denom = (n - 1) if sample else n
    return sum((x - m) ** 2 for x in values) / denom

def std_dev(values, sample=True):
    """Return the standard deviation."""
    return math.sqrt(variance(values, sample=sample))

def covariance(x, y, sample=True):
    """Return the covariance between two equal-length lists."""
    if len(x) != len(y) or len(x) < 2:
        raise ValueError("Inputs must have the same length (>= 2).")
    mx, my = mean(x), mean(y)
    denom = (len(x) - 1) if sample else len(x)
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / denom

def correlation(x, y):
    """Return the Pearson correlation coefficient between x and y."""
    sx, sy = std_dev(x), std_dev(y)
    if sx == 0 or sy == 0:
        raise ValueError("Standard deviation cannot be zero.")
    return covariance(x, y) / (sx * sy)

if __name__ == "__main__":
    sample_x = [10, 12, 15, 18, 20]
    sample_y = [22, 25, 29, 35, 40]
    print(f"Mean X: {mean(sample_x):.2f}")
    print(f"Std Dev X: {std_dev(sample_x):.2f}")
    print(f"Correlation(X, Y): {correlation(sample_x, sample_y):.4f}")
