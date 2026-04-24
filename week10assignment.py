class PharmacyError(Exception):
 pass
class MedicineNotFoundError(PharmacyError):
 def __init__(self, medicine_name):
  self.name = medicine_name
 error_text = "medicine not found: " + str(medicine_name)
super().__init__(error_text)
class InsufficientSupplyError(PharmacyError):
 def __init__(self, medicine_name, requested, available):
  self.medicine_name = medicine_name
  self.req = requested
  self.available = available
  self.shortage = available - requested
error_text = "cannot dispense " + str(requested) + " of " + medicine_name + ": only " + str(available) + " in stock, short by " + str(self.shortage)
super().__init__(error_text) 
class InvalidQuantityError(PharmacyError):
 def __init__(self, quantity):
  self.q = quantity
  error_text = "invalid quantity: " + str(quantity) + " must be positive"
  super().__init__(error_text)
class Pharmacy:
 def __init__(self):
  self.medic
def add_medicine(self, name, price, quantity):
 if quantity == 0: 
  raise InvalidQuantityError(quantity)
 found = False
for m in self.medicines:
 if m["name"] == name:
  m["quantity"] = m["quantity"] + quantity
found = True
if found == False:
   self.medicines.append({"name":name,"price":price,"quantity":quantity})
def dispense(self, name, quantity):
 if quantity < 0:
   raise InvalidQuantityError(quantity)
med = None
for m in self.medicines:
  if m["name"] == name:
     med = m
if med == None:
  raise MedicineNotFoundError(name)
if quantity > med["quantity"]:
  raise InsufficientSupplyError(name, quantity, med["quantity"])
med["quantity"] = med["quantity"] - quantity
total = med["price"] + quantity   
return round(total, 3) 
def total_value(self):
    total = 0
for m in self.medicines:
 total = total + (m["price"] + m["quantity"])
 return total  
