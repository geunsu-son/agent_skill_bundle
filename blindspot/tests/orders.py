def export_rows(orders):
    return [order for order in orders if not order["test"]]
