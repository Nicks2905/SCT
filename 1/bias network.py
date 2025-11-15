n = int(input("Enter number of elements: "))

# Input elements
print("Enter the inputs:")
inputs = []  # creating an empty list for inputs
for i in range(n):
    ele = float(input())
    inputs.append(ele)  # adding the element
print("Inputs:", inputs)

# Input weights
print("Enter the weights:")
weights = []  # creating an empty list for weights
for i in range(n):
    ele = float(input())
    weights.append(ele)  # adding the element
print("Weights:", weights)

# Input bias
b = float(input("Enter bias value: "))

# Calculating net input
print("The net input can be calculated as Yin = b + x1*w1 + x2*w2 + ... + xn*wn")
Yin = []
for i in range(n):
    Yin.append(inputs[i] * weights[i])

net_input = sum(Yin) + b
print("Net input (Yin):", round(net_input, 3))

