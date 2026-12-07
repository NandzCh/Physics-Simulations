import numpy as np
import scipy.differentiate as sp
A = np.matrix([[-13, 2, 4], [2, -11, 6], [4, 6, -15]])
B = np.matrix([5, -10, 5]).T
X = np.linalg.solve(A, B)
Eigenvalues, Eigenvectors = np.linalg.eig(A)
print(X)
print(Eigenvalues)
print(Eigenvectors)


f = lambda x: x**2 + 2*x + 1
x0 = 0
tolerance = 1e-6
iter = 0
error = 1
while error > tolerance and iter < 100:
    d = sp.derivative(f, x0)
    x1 = x0 - f(x0)/d.df
    error = abs(x1 - x0)
    x0 = x1
    iter += 1
print(x0)