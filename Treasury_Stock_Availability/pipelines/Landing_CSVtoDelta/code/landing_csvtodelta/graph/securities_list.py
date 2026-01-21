from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from landing_csvtodelta.config.ConfigStore import *
from landing_csvtodelta.udfs import *

def securities_list(spark: SparkSession) -> DataFrame:
    return spark.read\
        .schema(
          StructType([
            StructField("security_id", StringType(), True), StructField("security_name", StringType(), True), StructField("currency", StringType(), True), StructField("start_date", StringType(), True), StructField("maturity_date", StringType(), True), StructField("issuer_type", StringType(), True)
        ])
        )\
        .option("header", True)\
        .option("sep", ",")\
        .csv("dbfs:/FileStore/tables/westpac/securities_list.csv/")
