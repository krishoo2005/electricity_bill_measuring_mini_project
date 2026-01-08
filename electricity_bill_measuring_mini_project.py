# Electricity Bill Management System
# Author: Krushna Aghade
# Branch: Electrical Engineering (3rd Year)

consumers = []   # list to store all consumer records


def calculate_bill(units):
    """
    Calculate electricity bill based on slab system
    """
    bill = 0

    if units <= 100:
        bill = units * 3
    elif units <= 200:
        bill = (100 * 3) + (units - 100) * 5
    else:
        bill = (100 * 3) + (100 * 5) + (units - 200) * 7

    return bill


def add_consumer():
    """
    Take consumer details and store them
    """
    consumer_id = input("Enter Consumer ID: ")
    name = input("Enter Consumer Name: ")
    units = int(input("Enter Units Consumed: "))

    amount = calculate_bill(units)

    consumer = {
        "ID": consumer_id,
        "Name": name,
        "Units": units,
        "Bill": amount
    }

    consumers.append(consumer)
    print("Consumer added successfully.")


def view_consumers():
    """
    Display all consumer records
    """
    if not consumers:
        print("No consumer records found.")
        return

    print("\nConsumer Billing Details:")
    for c in consumers:
        print(
            f"ID: {c['ID']} -- "
            f"Name: {c['Name']} -- "
            f"Units: {c['Units']} -- "
            f"Bill: Rs. {c['Bill']}"
        )


def main():
    """
    Main menu-driven system
    """
    while True:
        print("\nElectricity Bill Management System")
        print("1. Add Consumer")
        print("2. View Consumers")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            add_consumer()
        elif choice == "2":
            view_consumers()
        elif choice == "3":
            print("Exiting system.")
            break
        else:
            print("Invalid choice. Please try again.")


# Program execution starts here
main()
