from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from l1_treasury_stock_availability.config.ConfigStore import *
from l1_treasury_stock_availability.udfs import *

def trade_file_2_enriched(spark: SparkSession, trade_file_2_1: DataFrame) -> DataFrame:
    df1 = trade_file_2_1.groupBy(col("DEAL_ID"))

    return df1.agg(
        first(col("security_id")).alias("security_id"), 
        first(col("currency")).alias("currency"), 
        first(col("portfolio_name")).alias("portfolio_name"), 
        max(col("reval_date")).alias("reval_date"), 
        first(col("reval_value")).alias("reval_value")
    )
