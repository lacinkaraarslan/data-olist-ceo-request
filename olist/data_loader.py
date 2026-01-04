import pandas as pd
import os

DATA_DIR = "data"

def load_data():
    data = {}
    data["orders"] = pd.read_csv(os.path.join(DATA_DIR, "orders.csv"))
    data["order_items"] = pd.read_csv(os.path.join(DATA_DIR, "order_items.csv"))
    data["order_reviews"] = pd.read_csv(os.path.join(DATA_DIR, "order_reviews.csv"))
    data["sellers"] = pd.read_csv(os.path.join(DATA_DIR, "sellers.csv"))

    payments_path = os.path.join(DATA_DIR, "order_payments.csv")
    if os.path.exists(payments_path):
        data["order_payments"] = pd.read_csv(payments_path)

    return data
