from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from l1_treasury_stock_availability.config.ConfigStore import *
from l1_treasury_stock_availability.udfs import *

def join_by_deal_id(spark: SparkSession, trade_file_1: DataFrame, trade_file_2: DataFrame, ) -> DataFrame:
    return trade_file_1\
        .alias("trade_file_1")\
        .join(trade_file_2.alias("trade_file_2"), (col("trade_file_1.deal_id") == col("trade_file_2.DEAL_ID")), "inner")\
        .select(col("trade_file_1.deal_id").alias("deal_id"), col("trade_file_1.security_id").alias("security_id"), col("trade_file_1.currency").alias("currency"), col("trade_file_1.portfolio_name").alias("portfolio_name"), col("trade_file_1.location").alias("location"), col("trade_file_1.counterparty_name").alias("counterparty_name"), col("trade_file_1.face_value").alias("face_value"), col("trade_file_1.trader_name").alias("trader_name"), col("trade_file_1.trade_date").alias("trade_date"), col("trade_file_1.settlement_date").alias("settlement_date"), col("trade_file_1.maturity_date").alias("maturity_date"), col("trade_file_1.buy_sell").alias("buy_sell"), col("trade_file_1.trade_type").alias("trade_type"), col("trade_file_2.reval_date").alias("reval_date"), col("trade_file_2.reval_value").alias("reval_value"))
