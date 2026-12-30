def predict(x):
    return w1*x*x+w2*x+b

X = [1, 2, 3, 4, 5]

Y = [6, 17, 34, 57, 86]
w1 = 0
w2 = 0
b = 0


learning_rate = 0.004
epochs = 50000

n = len(X)

for i in range(epochs):
    total_dw1 = 0
    total_dw2 = 0
    total_db = 0
    total_sq_error = 0

    for j in range(n):
        prediction = predict(X[j])
        error = prediction - Y[j]
        dw1 = 2*X[j]*X[j]*error
        dw2 = 2*X[j]*error
        db = 2*error
        total_sq_error += error**2
        total_dw1 += dw1
        total_dw2 += dw2
        total_db += db

    avg_dw1 = total_dw1/n
    avg_dw2 = total_dw2/n
    avg_db = total_db/n

    w1 = w1 - learning_rate * avg_dw1
    w2 = w2 - learning_rate * avg_dw2
    b = b - learning_rate * avg_db

    if(i%100 == 0):
        MSE = total_sq_error/n
        print(f"Mean Squared Error = {MSE}")
print(f"w1 = {w1} w2 = {w2} b = {b}")

print(predict(11))
print(predict(15))
print(predict(100))