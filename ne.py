import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    #y=AX
    #X-1 y = A
    # theta = (XTX)^-1(XTY)
    X_mat = np.array(X)
    y_mat = 
    p1 = np.linalg.inv(X_mat.T @ X_mat)
    p2 = X_mat.T @ y
	return p1 @ p2
