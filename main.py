import pandas as pd

df = pd.read_csv('Mean, median and mode\Bestsellers with categories.csv')

df.head()
df.info()
print("Missing values per column:")
print(df.isnull().sum())

target_columns = ['User Rating', 'Price', 'Reviews']
for column in target_columns:
    print("Statistics for column:", column)
    mean_value = df[column].mean()
    print("Mean:", mean_value)

    median_value = df[column].median()
    print("Median:", median_value)

    mode_value = df[column].mode()[0]
    print("Mode:", mode_value)

print()