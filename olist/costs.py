import numpy as np

def compute_review_cost(order_reviews):
    # Varsayım: düşük review daha fazla "reputation cost"
    score_to_cost = {1: 30, 2: 15, 3: 5, 4: 0, 5: 0}

    df = order_reviews[["order_id", "review_score"]].dropna().copy()
    df["review_cost"] = df["review_score"].map(score_to_cost).fillna(0)

    return df.groupby("order_id", as_index=False)["review_cost"].sum()

def compute_operational_cost(order_items):
    # item sayısına bağlı lineer olmayan IT maliyeti (scale effect)
    item_counts = (
        order_items.groupby("order_id", as_index=False)
        .size()
        .rename(columns={"size": "item_count"})
    )

    # örnek non-linear fonksiyon
    item_counts["operational_cost"] = 2 * np.sqrt(item_counts["item_count"])

    return item_counts[["order_id", "operational_cost"]]
