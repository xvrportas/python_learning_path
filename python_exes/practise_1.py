# Given Data

payroll = {
    "Alice": 3200,
    "Bob": 4500,
    "Charlie": 2800,
    "Diana": 5100
}

for name, salary in payroll.items():
    net_salary = salary * 0.8

    if net_salary >= 3000:
      print(f"{name} revceives {net_salary} (High Earner)")
    else:
      print(f"{name} receives {net_salary} (Standard)")


invoices = [
    {"client": "TechCorp", "amount": 4200, "status": "overdue"},
    {"client": "BioLabs", "amount": 1800, "status": "paid"},
    {"client": "ApexLogistics", "amount": 5500, "status": "overdue"},
    {"client": "GreenRetail", "amount": 900, "status": "overdue"},
    {"client": "CloudArc", "amount": 3100, "status": "paid"}
]

print('--------------------------' \
'---------------------------------')

# Task Requirements

#Initialize an empty list called critical_followups = [].

#Initialize an accumulator variable called total_overdue = 0.

#Loop through invoices:

#Check if the invoice status is "overdue".

#If it is overdue, add its amount to total_overdue.

#Furthermore, if it is overdue AND the amount is greater than 3000, append the client name to critical_followups.

#Outside the loop, print total_overdue and critical_followups.

#Run it in your VS Code terminal and paste your output or code!

critical_followups = []

total_overdue = 0

for inv in invoices:
   if inv['status'] == 'overdue':
     total_overdue += inv["amount"]
     if inv["amount"] >= 3000:
      critical_followups.append(inv['client'])

print(total_overdue)
print (critical_followups)
   
print('--------------------------' \
'---------------------------------')

budgets = {
    "Engineering": 45000,
    "Marketing": 28000,
    "Sales": 35000,
    "Operations": 18000
}

actual_spend = {
    "Engineering": 48200,
    "Marketing": 24500,
    "Sales": 39100,
    "Operations": 17200
}



print(type(inv))