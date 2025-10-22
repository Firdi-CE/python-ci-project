# Import necessary libraries
import pandas as pd # Used for data manipulation and analysis
import io         # Used to treat the raw text data as a file

# --- 1. Data Loading ---

# Since this script will run in a CI environment, it needs to read from a file.
# We'll assume 'articles.csv' is in the same directory.
try:
    df = pd.read_csv('articles.csv')
except FileNotFoundError:
    print("Error: 'articles.csv' not found. Make sure the file is in the repository.")
    exit()

# --- 2. Data Analysis ---

# Calculate the Engagement Score using the formula: (Likes * 1) + (Comments * 2).
df['Engagement_Score'] = (df['Likes'] * 1) + (df['Comments'] * 2)

# Sort the DataFrame by the score in descending order and select the top 3 rows.
top_articles = df.sort_values(by='Engagement_Score', ascending=False).head(3)

# Group the data by category and calculate the mean (average) of the view count for each.
# .round(0).astype(int) is used to present the result as a clean whole number.
category_analysis = df.groupby('Category')['View_Count'].mean().round(0).astype(int)


# --- 3. Report Generation ---

# Open 'summary_report.txt' in write mode ('w') to create and write to the file.
with open('summary_report.txt', 'w') as f:
  # Write the Top Articles Section
  f.write("--- Top 3 Most Engaging Articles ---\n\n")
  # Loop through the top_articles DataFrame to write each entry.
  for index, row in top_articles.iterrows():
    title = row['Title']
    score = row['Engagement_Score']
    f.write(f"Title: {title}\n")
    f.write(f"Score: {int(score)}\n\n")

  # Write the Category Analysis Section
  f.write("\n--- Average Views per Category ---\n\n")
  # Use .to_string() for a clean text representation of the category analysis table.
  f.write(category_analysis.to_string())

# Final confirmation message
print("Analysis complete. 'summary_report.txt' has been generated successfully!")
