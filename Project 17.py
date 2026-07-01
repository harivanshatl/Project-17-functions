def amt(bill_amount,paid_amt):
    rtn_amt = bill_amount - paid_amt
    return rtn_amt
bill_amount = float(input("enter the total bill amount"))
paid_amt = float(input("enter the amount paid by the customer"))
print("total bill amount=",bill_amount)
print("amount paid by customer",paid_amt)
print("debt owed by the customer")
print(amt(bill_amount,paid_amt))
