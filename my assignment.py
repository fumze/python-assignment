print("0 = Single")
print("1 = Married Filing Jointly")
print("2 = Married Filing Separately")
print("3 = Head of Household")

status_input = input("Enter filing status (0-3): ")
income_input = input("Enter taxable income: ")

if status_input.isdigit() == False:
    print("Error: filing status must be a number")
    quit()

try:
    income = float(income_input)
except:
    print("Error: income must be a number")
    quit()

status = int(status_input)

tax = 0.0
previous = 0.0

if status == 0:
    limits = [8350, 33950, 82250, 171550, 372950]
    rates  = [0.10, 0.15, 0.25, 0.28, 0.33]

elif status == 1:
    limits = [16700, 67900, 137050, 208850, 372950]
    rates  = [0.10, 0.15, 0.25, 0.28, 0.33]

elif status == 2:
    limits = [8350, 33950, 68525, 104425, 186475]
    rates  = [0.10, 0.15, 0.25, 0.28, 0.33]

elif status == 3:
    limits = [11950, 45500, 117450, 190200, 372950]
    rates  = [0.10, 0.15, 0.25, 0.28, 0.33]

else:
    print("Invalid filing status")
    quit()

i = 0
while i < len(limits):
    if income > limits[i]:
        tax = tax + (limits[i] - previous) * rates[i]
        previous = limits[i]
    else:
        tax = tax + (income - previous) * rates[i]
        break
    i = i + 1

if income > previous:
    tax = tax + (income - previous) * 0.35

print("Total tax owed:", round(tax, 2))
