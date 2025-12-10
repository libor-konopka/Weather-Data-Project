import pandas as pd

# 1. EXTRACTING DATA FROM CSV FILES
data = pd.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")

# 2. ACCESSING SPECIFIC COLUMNS
gray_squirrels_count = len(data[data["Primary Fur Color"] == "Gray"])
red_squirrels_count = len(data[data["Primary Fur Color"] == "Cinnamon"])
black_squirrels_count = len(data[data["Primary Fur Color"] == "Black"])

print(f"Gray Squirrels: {gray_squirrels_count}")
print(f"Red Squirrels: {red_squirrels_count}")
print(f"Black Squirrels: {black_squirrels_count}")

# 3. CREATING A SUMMARY DATAFRAME AND EXPORTING TO CSV
data_dict = {
    "Fur Color": ["Gray", "Cinnamon", "Black"],
    "Count": [gray_squirrels_count, red_squirrels_count, black_squirrels_count]
}
summary_df = pd.DataFrame(data_dict)
summary_df.to_csv("squirrel_color_count.csv")

print("Summary CSV file created: squirrel_color_count.csv")