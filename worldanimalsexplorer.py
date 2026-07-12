
#1) Add the activity details.
#   a) Mention the topic as "Seaborn Library in Python".
 #  b) Mention the activity name as "World Animals Explorer".
import seaborn as sns
import matplotlib.pyplot as plt
penguins = sns.load_dataset('penguins').dropna()
print("first five rows of the penguin dataset:")
print(penguins.head())
print(penguins.info())
print(penguins.describe())
print("Unique species in the penguin dataset:")
print(penguins_species := penguins['species'].unique())
print("Unique islands in the penguin dataset:")
print(penguins_islands := penguins['island'].unique())
sns.histplot(data=penguins, x='body_mass_g', bins=20,color='blue')
plt.title('Penguin Body Mass Distribution')
plt.xlabel('Body Mass (g)')
plt.ylabel('Count')
plt.show()
sns.kdeplot(data=penguins, x='flipper_length_mm', hue='species', fill=True)
plt.title('Penguin Flipper Length Distribution')
plt.xlabel('Flipper Length (mm)')
plt.ylabel('Density')
plt.show()
sns.scatterplot(data=penguins, x='flipper_length_mm', y='body_mass_g', hue='species')
plt.title('Flipper Length vs Body Mass')
plt.xlabel('Flipper Length (mm)')
plt.ylabel('Body Mass (g)')
plt.show()
correlation_matrix = penguins.corr(numeric_only=True)
print("Correlation table:")
print(correlation_matrix)
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.show()



#2) Import the required libraries.
#   a) Import `seaborn` as `sns` for data visualisation.
#   b) Import `matplotlib.pyplot` as `plt` for chart titles and labels.

#3) Load and clean the penguin dataset.
#   a) Use `sns.load_dataset()` to load the penguins data.
#   b) Use `dropna()` to remove rows with missing values.
#   c) Display the first five rows using `head()`.
#   d) Display data information using `info()`.
#   e) Display summary statistics using `describe()`.
#   f) Show unique species and island names.

#4) Create a histogram.
#  a) Use `sns.histplot()` to show penguin body mass.
#   b) Set the number of bars using `bins`.
#   c) Add a title and axis labels.
#   d) Use `plt.show()` to display the chart.

#5) Create KDE charts.
#   a) Use `sns.kdeplot()` to show flipper length distribution.
#   b) Use `hue='species'` to compare species.
#   c) Use `fill=True` to fill the curves.
#   d) Create a histogram with a KDE curve using `kde=True`.

#6) Create a scatter plot.
#  a) Use `sns.scatterplot()` to compare flipper length and body mass.
#  b) Use species colours to separate penguin groups.
#  c) Add a title and axis labels.

#7) Create a correlation heatmap.
#   a) Use `corr()` to find relationships between numeric columns.
#   b) Print the correlation table.
#   c) Use `sns.heatmap()` to display the values visually.
#   d) Use `annot=True` to show correlation numbers inside the heatmap.
