import pandas as pd

df = pd.read_csv("data/product_price_dataset.csv")

average_price = df["Price"].mean()

print(f"Середня ціна товару: {average_price:.2f}")