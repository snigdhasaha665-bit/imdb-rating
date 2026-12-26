import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.DataFrame({
    'runtime': [120, 150, 90, 200, 180, 200, 140, 130],
    'imdb rating': [7.5, 8.2, 6.8, 9.0, 8.5, 7.9, 7.0, 6.5],
})

print(data.head())
print(data.isnull().sum())

plt.hist(data['runtime'])
plt.xlabel('Runtime (minutes)')
plt.ylabel('Number of Movies')
plt.title('Distribution of Movie Runtime')
plt.show()

plt.hist(data['imdb rating'])
plt.xlabel('IMDB Rating')
plt.ylabel('Number of Movies')
plt.title('Distribution of IMDB Ratings')
plt.show()

bins_runtime = np.arange(0, 250, 30)
plt.hist(data['runtime'], bins=bins_runtime, edgecolor='black', color='skyblue')

plt.xlabel('Number of Movies')
plt.ylabel('Runtime (minutes)')
plt.title('Runtime with bins')
plt.show()


bins_rating = np.arange(0, 10, 1)
plt.hist(data['imdb rating'], bins=bins_rating, edgecolor='black', color='lightgreen')

plt.xlabel('Number of Movies')
plt.ylabel('IMDB Rating')
plt.xticks(bins_rating)
plt.title('IMDB Rating with bins')
plt.show()