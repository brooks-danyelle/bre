from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from l1_treasury_stock_availability.config.ConfigStore import *
from l1_treasury_stock_availability.udfs import *

def reformatted_data(spark: SparkSession, in0: DataFrame) -> DataFrame:
    return in0.select(
        col("deal_id"), 
        col("security_id"), 
        col("currency"), 
        col("portfolio_name"), 
        col("location"), 
        col("counterparty_name"), 
        col("face_value"), 
        col("trader_name"), 
        col("trade_date"), 
        col("settlement_date"), 
        col("maturity_date"), 
        col("buy_sell"), 
        col("trade_type"), 
        col("reval_date"), 
        col("reval_value"), 
        col("security_name"), 
        col("start_date"), 
        col("issuer_type"), 
        lookup("portfolio_to_GL", col("portfolio_name")).getField("GL_Level_1").alias("GL_Level_1"), 
        lookup("portfolio_to_GL", col("portfolio_name")).getField("GL_Level_2").alias("GL_Level_2"), 
        lookup("portfolio_to_GL", col("portfolio_name")).getField("GL_Level_3").alias("GL_Level_3")
    )
