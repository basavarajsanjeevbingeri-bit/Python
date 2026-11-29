phone_ledger = {
    "Rama" : "1234",
    "Seetha" : "9876",
    "Lakshmana" : "8234",
    "Rama" : "4321"
}

# print(phone_ledger)


# print(phone_ledger["Rama"])

# # print(phone_ledger("Rama")) TypeError: 'dict' object is not callable.
# del phone_ledger["Rama"]
# print(phone_ledger)

# print(phone_ledger.pop("Lakshmana"))
# print(phone_ledger)

# print(phone_ledger.popitem()) delete the last item 

# print(phone_ledger.clear()) delete entire dictionary 

print(phone_ledger.keys()) #only keys 

print(phone_ledger.values()) # only values 

print(phone_ledger.items()) #both key values in tuple list

for i in phone_ledger:
    print(i)                 # only keys 
    
for i in phone_ledger:
    print(phone_ledger[i])   # only values 
    
    
for i in phone_ledger.items():  # key and values one by one 
    print(i)                   