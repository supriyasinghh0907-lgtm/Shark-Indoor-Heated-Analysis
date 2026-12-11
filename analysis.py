"""Competitive analysis for Shark indoor heated products.
Reads the public spec matrix and review themes, prints the gap analysis,
and draws the white space map (price vs. number of functions)."""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

m = pd.read_csv("data/competitive_matrix.csv")
r = pd.read_csv("data/review_themes.csv")

m["functions"] = 1 + m.purifies.str.startswith("Yes").astype(int) + m.cools.str.startswith("Yes").astype(int)
m["price"] = m.street_price_usd.fillna(m.list_price_usd)

print("Heat output and warranty vs. Shark")
print(m[["product", "heat_watts", "warranty_years", "weight_lb", "price"]].to_string(index=False))

print("\nReview themes by sentiment")
print(r.groupby(["product", "sentiment"]).size().unstack(fill_value=0))

# white space map
LABELS = {"Lasko": ("Lasko tower", (-10, 14)), "Vornado": ("Vornado VH200", (-20, -22)),
          "De'Longhi": ("De'Longhi tower", (-10, 14))}
fig, ax = plt.subplots(figsize=(8, 5))
plotted = m.dropna(subset=["price"])
for _, row in plotted.iterrows():
    shark = row.brand == "Shark"
    ax.scatter(row.price, row.heat_watts, s=row.functions * 260, alpha=0.85,
               color="#1F3864" if shark else "#9aa5b1", zorder=3)
    name, off = LABELS.get(row.brand, (f"Shark {row['product'].split(' (')[0]}", (14, -4)))
    ax.annotate(name, (row.price, row.heat_watts), textcoords="offset points", xytext=off, fontsize=8)
ax.add_patch(plt.Rectangle((195, 1460), 110, 80, color="#2e7d32", alpha=0.15, zorder=1))
ax.text(200, 1478, "White space:\nfull 1500W heat in a\npremium 2-in-1", fontsize=8, color="#1b5e20")
ax.set_xlim(0, 320); ax.set_ylim(900, 1620)
ax.set_xlabel("Street price (USD)"); ax.set_ylabel("Heat output (watts)")
ax.set_title("Indoor heated: price vs. heat output (bubble size = number of functions)", fontsize=10)
ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("charts/white_space_map.png", dpi=160)
print("\nwrote charts/white_space_map.png")
