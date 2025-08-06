def print_message():
    print("I'm sorry, I did not understand your selection. Please enter the corresponding letter or word for your response.")

def order_latte():
    res = input("What kind of latte would you like?\n[a] Latte\n[b] Non-fat latte\n[c] Soy latte\n> ").lower()
    if res == "a" or res == "latte":
        return "latte"
    elif res == "b" or res == "non-fat latte":
        return "non-fat latte"
    elif res == "c" or res == "soy latte":
        return "soy latte"
    else:
        print_message()
        return order_latte()

def get_drink_type():
    res = input("What type of drink would you like?\n[a] Brewed coffee\n[b] Mocha\n[c] Latte\n> ").lower()
    if res == "a" or res == "brewed coffee":
        return "brewed coffee"
    elif res == "b" or res == "mocha":
        return "mocha"
    elif res == "c" or res == "latte":
        return order_latte()
    else:
        print_message()
        return get_drink_type()

def get_size():
    res = input("What size drink can I get for you?\n[a] Small\n[b] Medium\n[c] Large\n> ").lower()
    if res == "a" or res == "small":
        return "small"
    elif res == "b" or res == "medium":
        return "medium"
    elif res == "c" or res == "large":
        return "large"
    else:
        print_message()
        return get_size()

def coffee_bot():
    print("Welcome to the cafe!")
    size = get_size()
    drink_type = get_drink_type()
    print("Alright, that's a " + size + " " + drink_type + "!")
    name = input("Can I get your name, please? ")
    print("Thanks, " + name + "! Your drink will be ready shortly.")

coffee_bot()
