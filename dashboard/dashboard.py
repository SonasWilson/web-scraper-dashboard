import pandas as pd
import plotly.express as px

df = pd.read_csv("../data/products.csv")

# Price Histogram
fig1 = px.histogram(df, x="price", nbins=20,
                    title="Price Distribution of Books")
fig1.show()

# Rating Bar Chart
fig2 = px.bar(df["rating"].value_counts(),
              title="Rating Distribution")
fig2.show()
