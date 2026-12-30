

def mean(X):
    total =0
    for x in X:
        total += x
    return total / len(X)

def standard_deviation(X):
    avg = mean(X)
    summation = 0
    for x in X:
        summation += (x-avg)**2
    return (summation/len(X))**0.5

def standardizeValue(num,avg,sigma):
    return (num-avg)/sigma

def standardizeInput(num,X):
    avg = mean(X)
    sigma = standard_deviation(X)
    if sigma == 0:
        raise ValueError("Standard Deviation is zero")
    return standardizeInput(num, avg, sigma)

def standardize(X):
    avg = mean(X)
    sigma = standard_deviation(X)
    if sigma == 0:
        raise ValueError("Standard Deviation is zero")
    X_standard = []
    for x in X:
        val = standardizeValue(x,avg,sigma)
        X_standard.append(val)    
    return X_standard

def normalizeInput(num,X):
    mini = min(X)
    maxi = max(X)
    return (num-mini)/(maxi-mini)

def normalize(X):
    X_norm = []
    for x in X:
        val = normalizeInput(x,X)
        X_norm.append(val)
    return X_norm

def predict(w,b,x):
    return w*x+b

def mse(w,b,X,Y):
    total = 0
    for x,y in zip(X,Y):
        error = predict(w,b,x) - y
        total += error * error
    return total / len(X)

def train(X,Y,learning_rate,print_every,epochs):
    w = b = 0
    n = len(X)
    for i in range(epochs):
        total_dw = 0
        total_db = 0

        for x,y in zip(X,Y):
            prediction = predict(w,b,x)
            error = prediction - y
            dw = 2*x*error
            db = 2*error
            total_dw += dw
            total_db += db

        avg_dw = total_dw/n
        avg_db = total_db/n

        w = w - learning_rate * avg_dw
        b = b - learning_rate * avg_db

        if(i%print_every == 0):
            MSE = mse(w,b,X,Y)
            print(f"Mean Squared Error = {MSE}")
    print(f"w = {w} b = {b}")
    return w, b


if __name__ == "__main__":
    X = [10, 20, 30, 40, 50]

    Y = [5, 9, 13, 17, 21]

    X2 = standardize(X)
    X1 = normalize(X)
    print(f"norm = {X1}\nstandard = {X2}")
    w, b = train(X,Y,0.0005,10000,10000)
    w1, b1 = train(X1,Y,0.5,10000,10000)
    w2, b2 = train(X2, Y, 0.5, 10000, 10000)

    # print(predict(w1,b1,normalizeInput(60,X)))
    # print(predict(w,b,15))
    # print(predict(w,b,100))