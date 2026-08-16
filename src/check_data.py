import pandas as pd
df = pd.read_csv("data/transcripts.csv")
print(df)
print("Total chars:", df["n_chars"].sum())
