import json

# create data
'''
#single dictionary
test_cases = {
    "id":"TC_001",
    "title":"verify login success",
    "preconditions":"Chrome Browser",
    "steps":"open-click-insert-check",
    "expected":"Login Success"
}
'''
test_cases = [
    {
        "id":"TC_001",
        "title":"verify login success",
        "preconditions":"Chrome Browser",
        "steps":"open-click-insert-check",
        "expected":"Login Success"
    },
    {
        "id":"TC_002",
        "title":"Add product to cart",
        "preconditions":"product page",
        "steps":"1.open shoes product,2.click add to cart",
        "expected":"product should be added to cart"
    },
    {
        "id":"TC_003",
        "title":"Add multiple product to the cart",
        "preconditions":"product listing available",
        "steps":"1.open multiple product, 2.click add to cart",
        "expected":"Both products should appear on cart"
    }
]

#Store the data in JSON file
with open("test.json","w") as f:
    json.dump(test_cases, f, indent=" ")

print("Data Saved !")

with open("test.json", "r") as f:
    loaded_data = json.load(f)

#display all the data
'''
#for single dictionary
print("ID : ", loaded_data["id"])
print("TITLE : ", loaded_data["title"])
'''
#for multiple 
print("ID : ", loaded_data[1]["id"])
print("TITLE : ", loaded_data[0]["title"])
print("TOTAL DATA : ", loaded_data[2])
