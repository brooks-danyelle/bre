from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from .config import *
from l2_tagging.udfs import *

def join_deals_and_securities_1(spark: SparkSession, in0: DataFrame, in1: DataFrame, ) -> DataFrame:
    return in0\
        .alias("in0")\
        .join(in1.alias("in1"), (col("in0.deal_id") == col("in1.DEAL_ID")), "inner")\
        .select(col("in1.DEAL_ID").alias("DEAL_ID"), col("in1.SECURITY_ID").alias("SECURITY_ID"), col("in1.CURRENCY").alias("CURRENCY"), col("in1.PORTFOLIO_NAME").alias("PORTFOLIO_NAME"), col("in1.LOCATION").alias("LOCATION"), col("in1.COUNTERPARTY_NAME").alias("COUNTERPARTY_NAME"), col("in1.FACE_VALUE").alias("FACE_VALUE"), col("in1.TRADER_NAME").alias("TRADER_NAME"), col("in0.TRADE_DATE").alias("TRADE_DATE"), col("in0.SETTLEMENT_DATE").alias("SETTLEMENT_DATE"), col("in0.MATURITY_DATE").alias("MATURITY_DATE"), col("in1.BUY_SELL").alias("BUY_SELL"), col("in1.TRADE_TYPE").alias("TRADE_TYPE"), col("in1.REVAL_DATE").alias("REVAL_DATE"), col("in1.REVAL_VALUE").alias("REVAL_VALUE"), col("in1.SECURITY_NAME").alias("SECURITY_NAME"), col("in1.START_DATE").alias("START_DATE"), col("in1.ISSUER_TYPE").alias("ISSUER_TYPE"), col("in1.GL_LEVEL_1").alias("GL_LEVEL_1"), col("in1.GL_LEVEL_2").alias("GL_LEVEL_2"), col("in1.GL_LEVEL_3").alias("GL_LEVEL_3"), col("in1.COUPON_RATE").alias("COUPON_RATE"), col("in1.EXCLUDE").alias("EXCLUDE"), col("in1.AUD_REVALUE").alias("AUD_REVALUE"))
