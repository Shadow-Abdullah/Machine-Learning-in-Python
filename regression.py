def predict(x):
    return w*x+b

X = [1, 2, 3, 4, 5]

Y = [1,3,5,7,9]
w = 34
b = 100

learning_rate = 0.01
epochs = 50000

n = len(X)

for i in range(epochs):
    total_dw = 0
    total_db = 0
    total_sq_error = 0

    for j in range(n):
        prediction = w*X[j]+b
        error = prediction - Y[j]
        dw = 2*X[j]*error
        db = 2*error
        error = error * error
        total_sq_error += error
        total_dw += dw
        total_db += db

    avg_dw = total_dw/n
    avg_db = total_db/n

    w = w - learning_rate * avg_dw
    b = b - learning_rate * avg_db

    if(i%100 == 0):
        MSE = total_sq_error/n
        print(f"Mean Squared Error = {MSE}")
print(f"w = {w} b = {b}")

print(predict(11))
print(predict(15))
print(predict(100))