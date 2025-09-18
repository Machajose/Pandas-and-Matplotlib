import pandas as pd   # pandas is the library we use for data
import matplotlib.pyplot as plt   # matplotlib is the library we use for charts

# Load the dataset from a CSV file (Iris dataset)
url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv"
data = pd.read_csv(url)

# Show the first 5 rows
print(data.head())

# Show info about the dataset (columns and data types)
print(data.info())

# Bar Chart: Average Petal Length by Species
avg_petal = data.groupby("species")["petal_length"].mean()

avg_petal.plot(kind="bar")
plt.title("Average Petal Length by Species")
plt.xlabel("Species")
plt.ylabel("Average Petal Length (cm)")
plt.show()

# Histogram: Distribution of Sepal Length
plt.hist(data["sepal_length"], bins=10, color="skyblue", edgecolor="black")
plt.title("Distribution of Sepal Length")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Frequency")
plt.show()

# Scatter Plot: Sepal Length vs Petal Length
plt.scatter(data["sepal_length"], data["petal_length"], color="red")
plt.title("Sepal Length vs Petal Length")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Petal Length (cm)")
plt.show()
