from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from l3_gold_stockavailability.config.ConfigStore import *
from l3_gold_stockavailability.udfs import *

def total_aud_long_position_available(spark: SparkSession, issuer_type_gov_semi: DataFrame) -> DataFrame:
    df1 = issuer_type_gov_semi.groupBy(col("SECURITY_ID"), col("TRADE_TYPE"), col("BUY_SELL"))

    return df1.agg(
        first(col("LOCATION")).alias("LOCATION"), 
        first(col("GL_LEVEL_1")).alias("GL_LEVEL_1"), 
        sum(col("AUD_REVALUE")).alias("Total_AUD_Long_Position_Available"), 
        when(((col("trade_type") == lit("Bond")) & (col("buy_sell") == lit("b"))), lit("long stock"))\
          .when(((col("trade_type") == lit("Repo")) & (col("BUY_SELL") == lit("s"))), lit("reverse repo"))\
          .alias("ASSET"), 
        first(col("MATURITY_DATE")).alias("MATURITY_DATE"), 
        first(col("ISSUER_TYPE")).alias("ISSUER_TYPE")
    )
