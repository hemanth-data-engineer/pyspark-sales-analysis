from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count, sum, avg, year, month, rank
from pyspark.sql.window import Window
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DateType

spark = SparkSession.builder.appName("SalesAnalysis").master("local[*]").getOrCreate()

schema = StructType([
    StructField("order_id", IntegerType(), True),
    StructField("order_date", DateType(), True),
    StructField("product", StringType(), True),
    StructField("category", StringType(), True),
    StructField("region", StringType(), True),
    StructField("quantity", IntegerType(), True),
    StructField("price", IntegerType(), True),
])

sales = spark.read.option("header", True).schema(schema).csv("sales.csv")

print("Total rows:", sales.count())
sales.printSchema()
sales.show(5)

print("Missing region rows:", sales.filter(col("region").isNull()).count())

clean_sales = (
    sales.dropDuplicates(["order_id"])
    .fillna({"region": "Unknown"})
    .withColumn("revenue", col("quantity") * col("price"))
    .withColumn("order_year", year("order_date"))
    .withColumn("order_month", month("order_date"))
)

print("Category report")
clean_sales.groupBy("category").agg(
    count("*").alias("total_orders"),
    sum("quantity").alias("total_quantity"),
    sum("revenue").alias("total_revenue"),
    avg("revenue").alias("avg_order_revenue")
).orderBy(col("total_revenue").desc()).show()

print("Region report")
clean_sales.groupBy("region").agg(
    count("*").alias("total_orders"),
    sum("revenue").alias("total_revenue")
).orderBy(col("total_revenue").desc()).show()

print("Monthly revenue")
clean_sales.groupBy("order_year", "order_month").agg(
    sum("revenue").alias("monthly_revenue")
).orderBy("order_year", "order_month").show(12)

print("Top 3 products in each category")
product_revenue = clean_sales.groupBy("category", "product").agg(
    sum("revenue").alias("product_revenue")
)

window = Window.partitionBy("category").orderBy(col("product_revenue").desc())

product_revenue.withColumn("product_rank", rank().over(window)) \
    .filter(col("product_rank") <= 3) \
    .orderBy("category", "product_rank") \
    .show()

clean_sales.write.mode("overwrite").partitionBy("category").parquet("sales_cleaned_parquet")

print("Sales analysis completed successfully")
spark.stop()
