
import matplotlib
matplotlib.use('Agg')

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load iris dataset directly from seaborn
df = sns.load_dataset("iris")

# Scatter plot
plt.figure(figsize=(7,5))
sns.scatterplot(data=df, x="sepal_length", y="sepal_width", hue="species")
plt.title("Scatter Plot: Sepal Length vs Sepal Width")
plt.savefig("scatter_plot.png")

# Histograms
df.hist(figsize=(10,6), bins=12)
plt.suptitle("Histograms of Iris Features")
plt.savefig("histograms.png")

# Boxplot
plt.figure(figsize=(10,6))
sns.boxplot(data=df)
plt.title("Boxplots of Iris Features")
plt.savefig("boxplots.png")

