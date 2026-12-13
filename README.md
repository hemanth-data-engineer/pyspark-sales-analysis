# PySpark Sales Analysis

A PySpark ETL project that processes 100,000 sales records and generates business reports.

## Project Overview

This project generates a sales dataset, reads it using an explicit schema, cleans missing and duplicate records, creates revenue columns, and analyzes sales by category, region, and month.

## Features

- Explicit StructType schema
- Duplicate and missing-value handling
- Revenue calculation
- Category and region revenue reports
- Monthly revenue analysis
- Top 3 products in each category using window rank()
- Partitioned Parquet output by category

## Tech Stack

- Python
- PySpark
- Spark SQL concepts
- CSV
- Parquet

## How to Run


    python generate_sales_data.py
    python sales_analysis.py

## Results

- Input: 100,000 sales records
- Input CSV size: 4.7 MB
- Output Parquet size: 848 KB
- Top products: Laptop, Watch, Sofa, and Rice in their respective categories
