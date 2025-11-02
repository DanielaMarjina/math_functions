import math

v1=[1,2]
v2=[3,4]
v3=[5,6]
# Vector addition
add=[v1[i]+v2[i] for i in range(len(v1))]
# Dot product
dot=sum(v1[i]*v2[i] for i in range(len(v1)))
# Magnitudes and Cosine Similarity
magnitude_v1=math.sqrt(sum(v1[i]**2 for i in range(len(v1))))
magnitude_v2=math.sqrt(sum(v2[i]**2 for i in range(len(v2))))

cosine_similarity=dot/(magnitude_v1*magnitude_v2)

print("Addition:", add)
print("Dot Product:", dot)      
print("Magnitude of v1:", magnitude_v1)
print("Magnitude of v2:", magnitude_v2)
print("Cosine Similarity:", cosine_similarity)

import matplotlib.pyplot as plt
# Plotting the vectors 
#plt.quiver(0, 0, v1[0], v1[1], angles='xy', scale_units='xy', scale=1, color='r', label='v1')
#plt.quiver(0, 0, v2[0], v2[1], angles='xy', scale_units='xy', scale=1, color='b', label='v2')
#plt.xlim(-1, 5) 
#plt.ylim(-1, 5)
#plt.grid()
#plt.show()

def matrix_addition(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

def matrix_multiplication(A, B):
    result = [[0 for _ in range(len(B[0]))] for _ in range(len(A))]
    for i in range(len(A)):
        for j in range(len(B[0])):
            for k in range(len(B)):
                result[i][j] += A[i][k] * B[k][j]
    return result

def transpose_matrix(A):
    return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]


A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]

print("Matrix A:", A)
print("Matrix B:", B)
print("A + B:", matrix_addition(A, B))
print("A * B:", matrix_multiplication(A, B))
print("Transpose of A:", transpose_matrix(A))

import numpy as np
#aceeasi chestie
print(np.dot(A, B))

import random
import matplotlib.pyplot as plt

data=[random.randint(1,10)for _ in range(100)]

def mean(data):
    return sum(data)/len(data)
def variance(data):
    m=mean(data)
    return sum((x-m)**2 for x in data)/len(data)
def stddev(data):
    return variance(data)**0.5

print("Data:", data)
print("Mean:", mean(data))
print("Variance:", variance(data))  
print("Standard Deviation:", stddev(data))

plt.hist(data, bins=10, color="skyblue",edgecolor='black')
plt.title('Random Data Distribution')
plt.show()
#aceeasi chestie
#print(np.mean(data))

import math
import matplotlib.pyplot as plt

def derivative(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)

f = lambda x: x**2
x_values = [i for i in range(-10, 11)]
y_values = [f(x) for x in x_values]
deriv_values = [derivative(f, x) for x in x_values]

plt.plot(x_values, y_values, label="f(x) = x²")
plt.plot(x_values, deriv_values, label="f'(x) = 2x")
plt.legend()
plt.show()

import random

X = [i for i in range(10)]
y = [2 * x + 3 + random.uniform(-1, 1) for x in X]

def linear_regression(X, y):
    n = len(X)
    sum_x = sum(X)
    sum_y = sum(y)
    sum_xy = sum(x*y for x, y in zip(X, y))
    sum_x2 = sum(x**2 for x in X)
    
    m = (n*sum_xy - sum_x*sum_y) / (n*sum_x2 - sum_x**2)
    b = (sum_y - m*sum_x) / n
    return m, b

m, b = linear_regression(X, y)
# m (slope) arată cât crește y atunci când crește x cu 1 unitate.
print("Slope (m):", m)
# b (intercept) arată valoarea lui y când x este 0.
print("Intercept (b):", b)

import matplotlib.pyplot as plt

predicted = [m*x + b for x in X]

plt.scatter(X, y, label="Data")
plt.plot(X, predicted, color="red", label="Regression line")
plt.legend()
plt.show()

# Predict new values
new_x = [12, 15, 20]
new_y = [m*x + b for x in new_x]
print("Predictions:", list(zip(new_x, new_y)))


from sklearn.linear_model import LinearRegression
import numpy as np

model = LinearRegression()
model.fit(np.array(X).reshape(-1, 1), y)

print("Manual:", m, b)
print("Scikit-learn:", model.coef_[0], model.intercept_)










