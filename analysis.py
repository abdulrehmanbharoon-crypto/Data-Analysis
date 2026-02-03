import pandas as pd
import matplotlib.pyplot as plt

# Load CSV
df = pd.read_csv("data.csv")
print(df)

# Calculate averages
avg_math = df['Math'].mean()
avg_science = df['Science'].mean()
avg_english = df['English'].mean()

print("\nAverage Marks:")
print("Math:", avg_math)
print("Science:", avg_science)
print("English:", avg_english)

# Bar Chart
subjects = ['Math', 'Science', 'English']
averages = [avg_math, avg_science, avg_english]

plt.bar(subjects, averages)
plt.title("Average Marks by Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.show()

# Scatter Plot
plt.scatter(df['Math'], df['Science'])
plt.title("Math vs Science")
plt.xlabel("Math Marks")
plt.ylabel("Science Marks")
plt.show()

# Heatmap (Correlation)
corr = df[['Math', 'Science', 'English']].corr()

plt.imshow(corr)
plt.colorbar()
plt.xticks(range(len(corr)), corr.columns)
plt.yticks(range(len(corr)), corr.columns)
plt.title("Correlation Heatmap")
plt.show()