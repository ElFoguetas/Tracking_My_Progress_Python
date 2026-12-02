# Challenge: Workshop Inventory Filters

# 1. Build a list of the tools that are currently in stock, then print the
#    count and each tool's name.

# Expected output:
# 3 tools in stock:
# hammer
# tape measure
# sander

# 2. Build a list of the tools priced under $50, then print the count and
#    each tool as "name - $price".

# Expected output:
# 3 tools under $50:
# hammer - $12.50
# tape measure - $8.00
# sander - $34.00

# 3. Build a list of used tools, then print the count and each
#    tool's name.

# Expected output:
# 2 used tools:
# table saw
# sander

tools = [
    {
        "name": "cordless drill",
        "price": 89.0,
        "in_stock": False,
        "condition": "new",
    },
    {
        "name": "hammer",
        "price": 12.5,
        "in_stock": True,
        "condition": "new",
    },
    {
        "name": "table saw",
        "price": 450.0,
        "in_stock": False,
        "condition": "used",
    },
    {
        "name": "tape measure",
        "price": 8.0,
        "in_stock": True,
        "condition": "new",
    },
    {
        "name": "sander",
        "price": 34.0,
        "in_stock": True,
        "condition": "used",
    },
]

def in_stock(list):
    is_in_stock = []
    for stock in list:
        if stock["in_stock"]:
            is_in_stock.append(stock)
    return is_in_stock

is_in_stock = in_stock(tools)
print(f"{len(is_in_stock)} tools in stock:")
for stock in is_in_stock:
    print(f"{stock['name']}")
    
def under_fifty(list):
    is_under_fifty = []
    for under in list:
        if under["price"] <= 50:
            is_under_fifty.append(under)
    return is_under_fifty

is_under_fifty = under_fifty(tools)
print(f"{len(is_under_fifty)} tools under $50:")
for tool in is_under_fifty:
    print(f"{tool['name']} - ${tool['price']:.2f}")

def is_used(list):
    used = []
    for is_used in list:
        if is_used["condition"] == "used":
            used.append(is_used)
    return used

used = is_used(tools)
print(f"{len(used)} used tools:")
for usedd in used:
    print(f"{usedd['name']}")    