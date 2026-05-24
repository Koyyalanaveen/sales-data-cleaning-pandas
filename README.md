# Sales Data Cleaning using pandas

## Project Overview
This is a beginner-level data cleaning project created using Python and pandas.  
The goal of this project is to clean a messy sales dataset and prepare a final CSV file that can be used for reporting or dashboard creation.

## Dataset
The dataset contains sample sales order records with fields such as order ID, customer name, product, category, quantity, unit price, and order status.

The raw dataset includes common data quality issues such as:
- Missing product names
- Missing quantity values
- Missing unit prices
- Duplicate records
- Cancelled and completed orders

## Tools Used
- Python
- pandas
- CSV files

## Steps Performed
1. Loaded the messy sales dataset using pandas
2. Checked the shape of the dataset
3. Checked missing values column-wise
4. Checked duplicate records
5. Filled missing product names with `Unknown`
6. Filled missing quantity values with `0`
7. Filled missing unit prices with the average unit price
8. Removed duplicate rows
9. Created a new `Total_Sales` column
10. Created a `Sales_Category` column
11. Filtered only completed orders
12. Sorted the final data by total sales
13. Exported the cleaned data to a new CSV file

## Output
The final cleaned dataset is saved as:

```text
data/sales_cleaned.csv