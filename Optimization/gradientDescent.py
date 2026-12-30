x = 2
y = 3

learning_rate = 0.01
epsilon = 0.000001

for i in range(10_000):
    dx = 6*x+4*y
    dy = 4*x+10*y
    gradient_magnitude = (dx**2+dy**2)**0.5
    if(gradient_magnitude<epsilon):
        break

    x = x - learning_rate * dx
    y = y - learning_rate * dy


    if((i+1)%20==0):
        loss = 3*x**2+4*x*y+5*y**2
        print(f"Iteration {i+1}: Loss = {loss}")
loss = 3*x**2+4*x*y+5*y**2
print(f"Iterations needed = {i+1}\nCoordinates = ({x}, {y})\nloss = {loss}")