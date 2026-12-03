import pandas as pd

hsma_store_items_df = pd.DataFrame(
    [
        {"Item": "HSMA T-Shirts", "Units": 500, "Unit Cost": 11.99},
        {"Item": "I <3 HSMA Bumper Stickers", "Units": 3000, "Unit Cost": 0.30},
        {"Item": "HSMA Cat Bowls", "Units": 10, "Unit Cost": 15},
    ]
)

# Create a new ExcelWriter object
writer = pd.ExcelWriter("3_working_with_dataframes.xlsx", engine="xlsxwriter")

# Output the dataframe to excel
hsma_store_items_df.to_excel(writer, sheet_name="HSMA Store", index=False)

# Close the writer object
writer.close()
