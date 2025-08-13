# ohms_law.py

# Ask the user for current (I) in amperes
current = float(input("Enter the current (I) in amperes: "))

# Ask the user for resistance (R) in ohms
resistance = float(input("Enter the resistance (R) in ohms: "))

# Calculate voltage using Ohm's law: V = I * R
voltage = current * resistance

# Display the result
print(f"The voltage (V) is: {voltage} volts")
