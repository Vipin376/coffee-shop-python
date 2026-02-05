print('Welcome to the Coffee Shop!')
menu = {
    "Classic Coffee": {
        "Espresso": {"Small": 120, "Medium": 140, "Large": 160},
        "Americano": {"Small": 130, "Medium": 150, "Large": 170},
        "Cappuccino": {"Small": 150, "Medium": 170, "Large": 190},
        "Latte": {"Small": 160, "Medium": 180, "Large": 200},
        "Flat White": {"Small": 170, "Medium": 190, "Large": 210}
    },

    "Flavoured Coffee": {
        "Vanilla Latte": {"Small": 180, "Medium": 200, "Large": 220},
        "Caramel Latte": {"Small": 190, "Medium": 210, "Large": 230},
        "Hazelnut Cappuccino": {"Small": 200, "Medium": 220, "Large": 240},
        "Mocha": {"Small": 190, "Medium": 210, "Large": 230}
    },

    "Cold Coffee & Iced Drinks": {
        "Cold Coffee": {"Medium": 200, "Large": 230},
        "Iced Latte": {"Medium": 190, "Large": 220},
        "Iced Americano": {"Medium": 170, "Large": 200},
        "Iced Mocha": {"Medium": 210, "Large": 240},
        "Coffee Frappe": {"Medium": 220, "Large": 250}
    },

    "Tea & Other Hot Drinks": {
        "Masala Chai": {"Regular": 80},
        "Green Tea": {"Regular": 90},
        "Lemon Tea": {"Regular": 85},
        "Hot Chocolate": {"Regular": 160}
    },

    "Snacks & Bakery": {
        "Butter Croissant": {"Regular": 120},
        "Chocolate Muffin": {"Regular": 140},
        "Veg Sandwich": {"Regular": 150},
        "Grilled Cheese Sandwich": {"Regular": 170},
        "Garlic Bread": {"Regular": 130},
        "Brownie": {"Regular": 110}
    },

    "Desserts": {
        "Chocolate Cake Slice": {"Regular": 180},
        "Cheesecake Slice": {"Regular": 200},
        "Tiramisu Cup": {"Regular": 220},
        "Ice Cream Scoop": {"Regular": 90}
    }
}

addons = {
    "Extra Espresso Shot": 40,
    "Almond Milk": 50,
    "Soy Milk": 40,
    "Whipped Cream": 30,
    "Chocolate Syrup": 20,
    "Caramel Syrup": 20
}
def display_menu(menu):
    print("\n========== ☕ PYTHON BREW MENU ☕ ==========\n")

    for category, items in menu.items():
        print(f"\n🔹 {category}")
        print("-" * (len(category) + 4))

        for item, sizes in items.items():
            size_prices = []
            for size, price in sizes.items():
                size_prices.append(f"{size} - ₹{price}")

            # Join all sizes in one line
            print(f"{item} → " + ", ".join(size_prices))

    print("\n==========================================")

def display_addons(addons):
    print("\n🧋 ADD-ONS")
    print("-----------")
    for addon, price in addons.items():
        print(f"{addon} - ₹{price}")


display_menu(menu)
display_addons(addons)

order = []
total = 0

while True:
    print("\n📋 Categories:")
    categories = list(menu.keys())
    for i, cat in enumerate(categories, 1):
        print(f"{i}. {cat}")

    cat_choice = input("Select a category number: ")

    if not cat_choice.isdigit() or int(cat_choice) not in range(1, len(categories)+1):
        print("❌ Invalid category choice!\n")
        continue

    category = categories[int(cat_choice)-1]

    # Choose Item
    print(f"\n☕ Items in {category}:")
    items = list(menu[category].keys())
    for i, item in enumerate(items, 1):
        print(f"{i}. {item}")

    item_choice = input("Select an item number: ")

    if not item_choice.isdigit() or int(item_choice) not in range(1, len(items)+1):
        print("❌ Invalid item choice!\n")
        continue

    item_name = items[int(item_choice)-1]

    # Choose Size
    sizes = menu[category][item_name]
    print(f"\n📏 Available sizes for {item_name}:")
    size_list = list(sizes.keys())
    for i, size in enumerate(size_list, 1):
        print(f"{i}. {size} - ₹{sizes[size]}")

    size_choice = input("Select a size number: ")

    if not size_choice.isdigit() or int(size_choice) not in range(1, len(size_list)+1):
        print("❌ Invalid size choice!\n")
        continue

    size_name = size_list[int(size_choice)-1]
    price = sizes[size_name]

    order.append((item_name, size_name, price))
    total += price

    print(f"✅ Added {size_name} {item_name} - ₹{price} to your order!")

    # 🔁 Ask to continue
    more = input("\nWould you like to order anything else? (yes/no): ").strip().lower()
    if more != "yes":
        break
print("\n🧾 Your Order Summary")
print("----------------------")
for item, size, price in order:
    print(f"{size} {item} - ₹{price}")

print(f"\n💰 Total Bill: ₹{total}")

print("Thank you for visiting THE COFFEE SHOP ☕")