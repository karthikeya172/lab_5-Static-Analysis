"""
Inventory Management System
---------------------------
This module provides basic inventory operations such as adding, removing,
and viewing stock items. It demonstrates clean, secure, and PEP 8–compliant
Python coding practices without using global variables.
"""

import json


def add_item(stock_data, item_name, quantity=0):
    """
    Add an item to the stock with the given quantity.
    If the item already exists, increment its quantity.

    Args:
        stock_data (dict): Current inventory data.
        item_name (str): Name of the item to add.
        quantity (int): Quantity to add.
    """
    if item_name in stock_data:
        stock_data[item_name] += quantity
    else:
        stock_data[item_name] = quantity

    print(f"Item '{item_name}' added with quantity {quantity}.")


def remove_item(stock_data, item_name):
    """
    Remove an item from the stock if it exists.

    Args:
        stock_data (dict): Current inventory data.
        item_name (str): Name of the item to remove.
    """
    try:
        del stock_data[item_name]
        print(f"Item '{item_name}' removed successfully.")
    except KeyError:
        print(f"Item '{item_name}' not found in stock.")


def get_quantity(stock_data, item_name):
    """
    Get the quantity of a specific item.

    Args:
        stock_data (dict): Current inventory data.
        item_name (str): Name of the item.

    Returns:
        int: Quantity of the item, or 0 if not found.
    """
    return stock_data.get(item_name, 0)


def load_data(file_name):
    """
    Load stock data from a JSON file.

    Args:
        file_name (str): Path to the JSON file.

    Returns:
        dict: Loaded stock data.
    """
    try:
        with open(file_name, "r", encoding="utf-8") as file:
            data = json.load(file)
            print("Data loaded successfully.")
            return data
    except FileNotFoundError:
        print("No previous data file found; starting fresh.")
        return {}


def save_data(file_name, stock_data):
    """
    Save stock data to a JSON file.

    Args:
        file_name (str): Path to the JSON file.
        stock_data (dict): Inventory data to save.
    """
    with open(file_name, "w", encoding="utf-8") as file:
        json.dump(stock_data, file, indent=4)
    print("Data saved successfully.")


def print_data(stock_data):
    """
    Print all items and their quantities.

    Args:
        stock_data (dict): Current inventory data.
    """
    print("Current Inventory:")
    for item, qty in stock_data.items():
        print(f"{item}: {qty}")


def check_low_items(stock_data, threshold):
    """
    Check for items with quantities below a specified threshold.

    Args:
        stock_data (dict): Current inventory data.
        threshold (int): Minimum acceptable quantity.
    """
    low_items = {k: v for k, v in stock_data.items() if v < threshold}
    if low_items:
        print("Low stock items:")
        for item, qty in low_items.items():
            print(f"{item}: {qty}")
    else:
        print("No low stock items found.")


def main():
    """
    Main execution function to demonstrate inventory operations.
    """
    file_name = "inventory_data.json"
    stock_data = load_data(file_name)

    add_item(stock_data, "Apples", 10)
    add_item(stock_data, "Bananas", 5)
    remove_item(stock_data, "Oranges")

    print_data(stock_data)
    check_low_items(stock_data, 8)

    save_data(file_name, stock_data)


if __name__ == "__main__":
    main()
