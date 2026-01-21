from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from l1_treasury_stock_availability.config.ConfigStore import *
from l1_treasury_stock_availability.udfs import *

def join_by_security_id(spark: SparkSession, combined_trade_file: DataFrame, securities_list: DataFrame, ) -> DataFrame:
    return combined_trade_file\
        .alias("combined_trade_file")\
        .join(
          securities_list.alias("securities_list"),
          (col("securities_list.security_id") == col("combined_trade_file.security_id")),
          "left_outer"
        )\
        .where(col("combined_trade_file.trade_type").isin(lit("Bond"), lit("Repo")))\
        .select(col("combined_trade_file.deal_id").alias("deal_id"), col("combined_trade_file.security_id").alias("security_id"), col("combined_trade_file.currency").alias("currency"), col("combined_trade_file.portfolio_name").alias("portfolio_name"), col("combined_trade_file.location").alias("location"), col("combined_trade_file.counterparty_name").alias("counterparty_name"), col("combined_trade_file.face_value").alias("face_value"), col("combined_trade_file.trader_name").alias("trader_name"), col("combined_trade_file.trade_date").alias("trade_date"), col("combined_trade_file.settlement_date").alias("settlement_date"), col("combined_trade_file.maturity_date").alias("maturity_date"), col("combined_trade_file.buy_sell").alias("buy_sell"), col("combined_trade_file.trade_type").alias("trade_type"), col("combined_trade_file.reval_date").alias("reval_date"), col("combined_trade_file.reval_value").alias("reval_value"), col("securities_list.security_name").alias("security_name"), col("securities_list.start_date").alias("start_date"), col("securities_list.issuer_type").alias("issuer_type"))
