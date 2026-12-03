import numpy as np

def best_slope(xs, ys):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # return the slope of the line y = slope * x that fits them best
    x_arr, y_arr = np.array(xs), np.array(ys)
    return (np.dot(x_arr, y_arr))/(np.dot(x_arr, x_arr))
