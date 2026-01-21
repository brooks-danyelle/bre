from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from l2_tagging.config.ConfigStore import *
from l2_tagging.udfs import *

def apply_exchange_rates(spark: SparkSession, reformatted_trades: DataFrame) -> DataFrame:
    return reformatted_trades.select(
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
        col("MATURITY_DATE"), 
        col("BUY_SELL"), 
        col("TRADE_TYPE"), 
        col("REVAL_DATE"), 
        col("REVAL_VALUE"), 
        col("SECURITY_NAME"), 
        col("START_DATE"), 
        col("ISSUER_TYPE"), 
        col("GL_LEVEL_1"), 
        col("GL_LEVEL_2"), 
        col("GL_LEVEL_3"), 
        col("COUPON_RATE"), 
        col("EXCLUDE"), 
        round(
            when(
                (lookup("exchange_rate_table", col("CURRENCY")).getField("Conversion_Rule") == lit("multiply")), 
                (col("REVAL_VALUE") * lookup("exchange_rate_table", col("CURRENCY")).getField("Conversion_Rate"))
              )\
              .when((lookup("exchange_rate_table", col("CURRENCY")).getField("Conversion_Rule") == lit("divide")), (col("REVAL_VALUE") / lookup("exchange_rate_table", col("CURRENCY")).getField("Conversion_Rate")))
          )\
          .alias("AUD_REVALUE")
    )
