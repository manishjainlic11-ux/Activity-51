def change(p, q):
 return q - p

p = float(input("Enter the bill amount: "))
q = float(input("Enter the amount given to the shopkeeper: "))

print("Shopkeeper must return:", change(p, q), "$/ currency entered  ")
