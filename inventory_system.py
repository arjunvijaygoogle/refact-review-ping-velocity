# =============================================================================
# INSTRUCTIONS FOR WORKSHOP ORGANIZER:
# 1. Create a GitHub Repo named "gemini-workshop-assets".
# 2. Upload this file as 'inventory_system.py'.
# 3. Ask participants to clone this repo.
# =============================================================================

import time

# This system manages the warehouse
# Written by: The Intern (Last seen 2018)

class inv_sys:
    def __init__(self):
        self.db = [] # List of items
        self.sales = 0

    def add(self, n, p, q):
        # n is name, p is price, q is quantity
        item = {'name': n, 'price': p, 'qty': q}
        self.db.append(item)

    def check_stock(self, n):
        # Very efficient search algo
        for i in range(len(self.db)):
            if self.db[i]['name'] == n:
                return self.db[i]['qty']
        return 0

    def process_order(self, n, q_wanted, user_type):
        found = False
        for item in self.db:
            if item['name'] == n:
                found = True
                
                # BUG 1: No check if q_wanted is negative (User can return items by hacking)
                # BUG 2: No check if q_wanted > item['qty'] (Overselling)
                
                item['qty'] = item['qty'] - q_wanted
                
                # LOGIC FOR DISCOUNT
                discount = 0
                if user_type == 'admin':
                    discount = 0.50
                else:
                    if user_type == 'vip':
                        if q_wanted > 10:
                            discount = 0.20
                        else:
                            discount = 0.10
                    else:
                        if user_type == 'normal':
                            if q_wanted > 20:
                                discount = 0.05
                            else:
                                discount = 0
                        else:
                            discount = 0
                
                total = item['price'] * q_wanted * (1 - discount)
                self.sales += total
                print("Sold " + str(q_wanted) + " " + n + " for " + str(total))
                
                # BUG 3: Division by zero potential if total is 0 (e.g. 100% discount)
                tax = 100 / total 
                print("Tax calculated")

        if found == False:
            print("Item not found")

# TEST CODE
system = inv_sys()
system.add("Laptop", 1000, 5)
system.add("Mouse", 20, 50)

# Scenario 1: Valid Sale
system.process_order("Laptop", 1, "vip")

# Scenario 2: The Bug Trigger
# This will crash the program or cause logical data corruption
# system.process_order("Mouse", -5, "normal")
