import numpy as np

# Input initial weights
print('Enter weights:')
w11 = int(input('Weight w11 = '))
w12 = int(input('Weight w12 = '))
w21 = int(input('Weight w21 = '))
w22 = int(input('Weight w22 = '))
v1 = int(input('Weight v1 = '))
v2 = int(input('Weight v2 = '))

# Threshold value
theta = int(input('Threshold value (theta) = '))

# Input vectors for XOR
x1 = np.array([0, 0, 1, 1])
x2 = np.array([0, 1, 0, 1])
z = np.array([0, 1, 1, 0])  # desired output

con = 1  # control variable
y1 = np.zeros(4)
y2 = np.zeros(4)
y = np.zeros(4)

while con == 1:
    # Net input for hidden layer neurons
    zin1 = x1 * w11 + x2 * w12
    zin2 = x1 * w21 + x2 * w22
    print("zin1:", zin1)
    print("zin2:", zin2)

    # Activation for hidden layer neurons
    for i in range(4):
        y1[i] = 1 if zin1[i] >= theta else 0
        y2[i] = 1 if zin2[i] >= theta else 0

    # Net input for output neuron
    yin = y1 * v1 + y2 * v2

    # Activation for output neuron
    for i in range(4):
        y[i] = 1 if yin[i] >= theta else 0

    print("yin:", yin)
    print('Output of Net:')
    y = y.astype(int)
    print("y:", y)
    print("Desired z:", z)

    # Check if the network output matches XOR
    if np.array_equal(y, z):
        con = 0
        print("Net has learned the XOR function!")
    else:
        print("Net is not learning. Enter another set of weights and threshold value.")
        w11 = int(input('Weight w11 = '))
        w12 = int(input('Weight w12 = '))
        w21 = int(input('Weight w21 = '))
        w22 = int(input('Weight w22 = '))
        v1 = int(input('Weight v1 = '))
        v2 = int(input('Weight v2 = '))
        theta = int(input('Threshold value (theta) = '))

# Display final learned weights
print("\nMcCulloch-Pitts Net for XOR function")
print("Weights of Neuron Z1:", w11, w12)
print("Weights of Neuron Z2:", w21, w22)
print("Weights of Output Neuron Y:", v1, v2)
print("Threshold value:", theta)
