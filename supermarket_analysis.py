
import pandas as pd
import matplotlib.pyplot as plt

# Data Import
df = pd.read_csv("Dataset1.csv")

# Data Cleaning
df["Invoice ID"] = df["Invoice ID"].str.replace("-", "")
df["Date"] = df["Date"].astype("datetime64[us]")

df["Time"] = pd.to_datetime(
    df["Time"],
    format="%I:%M:%S %p"
).dt.strftime("%H:%M:%S")

df["Invoice ID"] = df["Invoice ID"].astype("int64")

cols = ["Payment", "Branch", "City", "Customer type", "Gender", "Product line"]
df[cols] = df[cols].apply(lambda x: x.str.strip().str.title())

df["gross margin percentage"] = df["gross margin percentage"].round(2)

cols2 = ["Tax 5%", "Sales", "cogs", "gross income"]
df[cols2] = df[cols2].apply(lambda x: x.round(2))

# Date Extraction
df["Year"] = df["Date"].dt.year
df["Month_name"] = df["Date"].dt.month_name()

# Profit Calculation
df["Profit"] = df["gross income"]

# Data Aggregation
x = df.groupby("Product line")["Sales"].sum()
z = df.groupby("Product line")["Invoice ID"].nunique()
a = df.groupby("Product line")["gross income"].sum()


# Dashboard Creation
fig, ax = plt.subplots(2, 2, figsize=(20, 8))

fig.set_facecolor("black")
fig.suptitle(
    "SUPERMARKET SALES ANALYSIS",
    color="white",
    fontsize=20,
    fontweight="bold"
)

# Titles
ax[0, 0].set_title("Sales Revenue By Category", fontweight="bold", color="white")
ax[0, 1].set_title("Profit by Product Line", fontweight="bold", color="white")
ax[1, 0].set_title("Invoice Distribution by Product Line", fontweight="bold", color="white")
ax[1, 1].set_title("Sales Transaction Value Distribution", fontweight="bold", color="white")


# Line Chart
ax[0, 0].plot(x.index, x.values, marker="o")
ax[0, 0].set_xticks(x.index)
ax[0, 0].tick_params(axis="both", labelrotation=45, colors="White")
ax[0, 0].set_facecolor("black")
ax[0, 0].grid()
ax[0, 0].set_axisbelow(True)
ax[0, 0].set_xlabel("Product line", color="white")
ax[0, 0].set_ylabel("Sales(₹) ", color="white")


# Bar Chart
ax[0, 1].bar(a.index, a.values)
ax[0, 1].tick_params(axis="both", labelrotation=45, colors="white")
ax[0, 1].set_facecolor("black")
ax[0, 1].grid()
ax[0, 1].set_axisbelow(True)
ax[0, 1].set_xlabel("Product Line", color="white")
ax[0, 1].set_ylabel("Profit(₹)", color="white")


# Pie Chart
ax[1, 0].pie(
    z.values,
    labels=z.index,
    autopct="%1.1f%%",
    explode=[0, 0, 0, 0, 0, 0.1],
    textprops={"fontweight": "bold"}
)

ax[1, 0].tick_params(axis="both", colors="white")
ax[1, 0].legend(
    loc="center left",
    bbox_to_anchor=(1, 0.5),
    fontsize=9
)


# Histogram
ax[1, 1].hist(df["Sales"], bins=20, edgecolor="black")
ax[1, 1].tick_params(axis="both", colors="white", labelrotation=45)
ax[1, 1].set_facecolor("black")
ax[1, 1].set_axisbelow(True)
ax[1, 1].grid()
ax[1, 1].set_xlabel("Transaction Amount(₹)", color="white")
ax[1, 1].set_ylabel(
    "Number of Transactions",
    fontsize=10,
    labelpad=10,
    color="white"
)


# Final Layout and Export
plt.tight_layout()

plt.savefig(
    "Supermarket_Analysis_Dashboard.png",
    dpi=300,
    bbox_inches="tight",
    facecolor=fig.get_facecolor()
)

plt.show()
