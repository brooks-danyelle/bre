from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from .config import *
from l2_tagging.udfs import *

def reformatted_join_deals_and_securities_1(spark: SparkSession, join_deals_and_securities: DataFrame) -> DataFrame:
    return join_deals_and_securities.select(
        col("DEAL_ID"), 
        col("SECURITY_ID"), 
        col("CURRENCY"), 
        col("PORTFOLIO_NAME"), 
        col("LOCATION"), 
        col("COUNTERPARTY_NAME"), 
        col("FACE_VALUE"), 
        col("TRADER_NAME"), 
        col("TRADE_DATE"), 
        col("SETTLEMENT_DATE"), 
        when((col("TRADE_TYPE") == lit("Repo")), date_add(col("MATURITY_DATE"), 900))\
          .otherwise(col("MATURITY_DATE"))\
          .alias("MATURITY_DATE"), 
        col("BUY_SELL"), 
        col("TRADE_TYPE"), 
        col("REVAL_DATE"), 
        col("REVAL_VALUE"), 
        col("SECURITY_NAME"), 
        col("START_DATE").cast(DateType()).alias("START_DATE"), 
        col("ISSUER_TYPE"), 
        col("GL_LEVEL_1"), 
        col("GL_LEVEL_2"), 
        col("GL_LEVEL_3"), 
        col("COUPON_RATE"), 
        col("EXCLUDE"), 
        col("AUD_REVALUE")
    )
