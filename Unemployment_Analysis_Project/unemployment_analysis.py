# ==========================================
# Unemployment Analysis - OIBSIP Task 2
# ==========================================


# Import Libraries

import pandas as pd
import numpy as np

import matplotlib.pyplot as plt
import seaborn as sns

import os


# Create output folder

os.makedirs("output", exist_ok=True)



# ==========================================
# Load Dataset
# ==========================================


data = pd.read_csv(
    "dataset/Unemployment in India.csv"
)


print("Original Columns:")
print(data.columns)



# First 5 rows

print("\nFirst 5 Rows")

print(data.head())



# Dataset Information

print("\nDataset Information")

print(data.info())



# Dataset Shape

print("\nDataset Shape")

print(data.shape)



# Missing Values

print("\nMissing Values")

print(data.isnull().sum())



# Save Dataset Information

with open(
    "output/dataset_info.txt",
    "w"
) as f:

    f.write("Dataset Shape:\n")
    f.write(str(data.shape))


    f.write("\n\nColumns:\n")
    f.write(str(list(data.columns)))


    f.write("\n\nMissing Values:\n")
    f.write(str(data.isnull().sum()))





# ==========================================
# Data Cleaning
# ==========================================


# Remove null values

data.dropna(inplace=True)



# Remove unwanted columns

data = data.loc[
    :,
    ~data.columns.str.contains('^Unnamed')
]



# Keep required columns

data = data.iloc[:,:6]



# Rename columns

data.columns = [

    'Region',
    'Date',
    'Frequency',
    'Estimated Unemployment Rate',
    'Estimated Employed',
    'Estimated Labour Participation Rate'

]



print("\nCleaned Columns")

print(data.columns)




# Convert Date column

data['Date'] = pd.to_datetime(
    data['Date']
)




# ==========================================
# Statistical Analysis
# ==========================================


print("\nStatistical Summary")

summary = data.describe()

print(summary)



summary.to_csv(
    "output/statistical_summary.csv"
)





# ==========================================
# Visualization
# ==========================================



# 1. Average unemployment rate by region


plt.figure(figsize=(12,6))


sns.barplot(

    x="Region",

    y="Estimated Unemployment Rate",

    data=data

)


plt.xticks(
    rotation=90
)


plt.title(
    "Average Unemployment Rate by Region"
)


plt.tight_layout()


plt.savefig(
    "output/unemployment_by_region.png"
)


plt.show()





# 2. Unemployment Trend


plt.figure(figsize=(10,5))


sns.lineplot(

    x="Date",

    y="Estimated Unemployment Rate",

    data=data

)


plt.title(
    "Unemployment Rate Trend During Covid-19"
)


plt.tight_layout()


plt.savefig(
    "output/unemployment_trend.png"
)


plt.show()






# 3. Employment Distribution


plt.figure(figsize=(8,5))


sns.histplot(

    data["Estimated Employed"],

    bins=30

)


plt.title(
    "Employment Distribution"
)


plt.tight_layout()


plt.savefig(
    "output/employment_distribution.png"
)


plt.show()






# 4. Correlation Heatmap


plt.figure(figsize=(6,5))


sns.heatmap(

    data.corr(numeric_only=True),

    annot=True

)


plt.title(
    "Correlation Heatmap"
)


plt.tight_layout()


plt.savefig(
    "output/correlation_heatmap.png"
)


plt.show()





# ==========================================
# Highest Unemployment Regions
# ==========================================


highest = data.groupby(

    "Region"

)[

    "Estimated Unemployment Rate"

].mean()



top_regions = highest.sort_values(

    ascending=False

).head(10)



print("\nHighest Unemployment Regions")

print(top_regions)



top_regions.to_csv(

    "output/highest_unemployment_regions.csv"

)






# Save final report


with open(

    "output/project_report.txt",

    "w"

) as f:


    f.write(
        "Unemployment Analysis Completed Successfully\n\n"
    )


    f.write(
        "Top 10 Highest Unemployment Regions:\n"
    )


    f.write(
        str(top_regions)
    )





print("\n================================")

print("Project Completed Successfully")

print("All outputs saved in output folder")

print("================================")