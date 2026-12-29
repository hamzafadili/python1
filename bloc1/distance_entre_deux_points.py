import math;
x1=float(input("donner x1:"));
x2=float(input("donner x2:"));
y1=float(input("donner y1:"));
y2=float(input("donner y2:"));
distance=float(math.sqrt((x2-x1)**2+(y2-y1)**2));
print(f"la distance :{distance:.2f}")