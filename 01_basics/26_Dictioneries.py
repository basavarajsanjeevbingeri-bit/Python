phone_ledger = {
    "Rama" : "1234",
    "Seetha" : "9876",
    "Lakshmana" : "8234",
    "Rama" : "4321"
}

# print(phone_ledger)


# print(phone_ledger["Rama"])

# # print(phone_ledger("Rama")) TypeError: 'dict' object is not callable.
del phone_ledger["Rama"]
print(phone_ledger)

print(phone_ledger.pop("Lakshmana"))
