import pandas as pd


def analyze_question(df, question):
    question = question.lower()

    # Top products by revenue
    if "top" in question and "revenue" in question and "product" in question:
        result = (
            df.groupby("product")["revenue"]
            .sum()
            .sort_values(ascending=False)
            .head(3)
        )
        return result

    # Total revenue
    if "total revenue" in question:
        return df["revenue"].sum()

    # Average price
    if "average price" in question:
        return df["price"].mean()

    # Units sold by category
    if "category" in question and "units" in question:
        result = df.groupby("category")["units_sold"].sum()
        return result

    return "Sorry, I couldn't understand the question yet."