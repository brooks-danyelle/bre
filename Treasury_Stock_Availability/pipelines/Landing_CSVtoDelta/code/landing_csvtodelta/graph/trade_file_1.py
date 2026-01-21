from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from landing_csvtodelta.config.ConfigStore import *
from landing_csvtodelta.udfs import *

def trade_file_1(spark: SparkSession) -> DataFrame:
    return spark.read\
        .schema(
          StructType([
            StructField("deal_id", IntegerType(), True), StructField("security_id", IntegerType(), True), StructField("currency", StringType(), True), StructField("portfolio_name", StringType(), True), StructField("location", StringType(), True), StructField("counterparty_name", StringType(), True), StructField("face_value", IntegerType(), True), StructField("trader_name", StringType(), True), StructField("trade_date", IntegerType(), True), StructField("settlement_date", IntegerType(), True), StructField("maturity_date", IntegerType(), True), StructField("buy_sell", StringType(), True), StructField("trade_type", StringType(), True)
        ])
        )\
        .option("header", True)\
        .option("inferSchema", True)\
        .option("sep", ",")\
        .csv("dbfs:/FileStore/tables/westpac/trade_file_1.csv/")
