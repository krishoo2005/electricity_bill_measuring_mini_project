# Simplified Electricity Bill Management System with Rate

consumers = []  # store consumer data in memory


def calculate_bill(units):
    """
    Simplified bill calculation:
    - Units <= 100 : 3/unit
    - Units > 200  : 5/unit
    - Others       : 4/unit
    Returns (bill_amount, rate_per_unit)
    """
    if units <= 100:
        rate = 3
    elif units > 200:
        rate = 5
    else:
        rate = 4

    bill = units * rate
    return bill, rate


def add_consumer():
    consumer_id = input("Enter Consumer ID: ")
    name = input("Enter Consumer Name: ")
    units = int(input("Enter Units Consumed: "))

    bill, rate = calculate_bill(units)

    consumer = {
        "ID": consumer_id,
        "Name": name,
        "Units": units,
        "Rate": rate,
        "Bill": bill
    }

    consumers.append(consumer)
    print("Consumer added successfully.")


def view_consumers():
    if not consumers:
        print("No consumer records found.")
        return

    print("\nConsumer Billing Details:")
    print("ID | Name | Units | Rate/unit | Bill")
    print("--------------------------------------")
    for c in consumers:
        print(f"{c['ID']} | {c['Name']} | {c['Units']} | {c['Rate']} | Rs. {c['Bill']}")


def main():
    while True:
        print("\nSimplified Electricity Bill Management System")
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


main()
