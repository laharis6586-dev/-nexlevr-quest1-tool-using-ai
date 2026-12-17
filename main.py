import json

# Load product prices from the tool file
with open("products.json", "r") as file:
    products = json.load(file)

def get_price(product_name):
    product_name = product_name.lower().strip()
    if product_name in products:
        return f"The price of {product_name} is Rs. {products[product_name]}"
    else:
        return "Sorry, this product is not available."

print("Nexlevr Quest 1: Tool-Using AI Price Look-Up")
print("Available products:", ", ".join(products.keys()))

while True:
    user_input = input("\nAsk me a product price (or type exit): ")
    if user_input.lower() == "exit":
        print("Goodbye!")
        break
    # Simple tool-using logic: extract product name from question
    found = False
    for product in products:
        if product in user_input.lower():
            print(get_price(product))
            found = True
            break
    if not found:
        print("Sorry, this product is not available.")
