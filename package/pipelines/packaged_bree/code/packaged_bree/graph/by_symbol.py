from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from packaged_bree.config.ConfigStore import *
from packaged_bree.functions import *

def by_symbol(
        spark: SparkSession,
        finance_silver_sp_500_stock_daily: DataFrame,
        finance_sp_500_companies: DataFrame,
) -> DataFrame:
    return finance_silver_sp_500_stock_daily\
        .alias("finance_silver_sp_500_stock_daily")\
        .join(
          finance_sp_500_companies.alias("finance_sp_500_companies"),
          (col("finance_silver_sp_500_stock_daily.symbol") == col("finance_sp_500_companies.Symbol")),
          "inner"
        )\
        .select(col("finance_sp_500_companies.Exchange").alias("Exchange"), col("finance_sp_500_companies.Shortname").alias("Shortname"), col("finance_sp_500_companies.Longname").alias("Longname"), col("finance_sp_500_companies.Sector").alias("Sector"), col("finance_sp_500_companies.Industry").alias("Industry"), col("finance_sp_500_companies.Currentprice").alias("Currentprice"), col("finance_sp_500_companies.Marketcap").alias("Marketcap"), col("finance_sp_500_companies.Ebitda").alias("Ebitda"), col("finance_sp_500_companies.Revenuegrowth").alias("Revenuegrowth"), col("finance_sp_500_companies.City").alias("City"), col("finance_sp_500_companies.State").alias("State"), col("finance_sp_500_companies.Country").alias("Country"), col("finance_sp_500_companies.Fulltimeemployees").alias("Fulltimeemployees"), col("finance_sp_500_companies.Longbusinesssummary").alias("Longbusinesssummary"), col("finance_sp_500_companies.Weight").alias("Weight"), col("finance_silver_sp_500_stock_daily.high").alias("high"), col("finance_silver_sp_500_stock_daily.adj_close").alias("adj_close"), col("finance_silver_sp_500_stock_daily.open").alias("open"), col("finance_silver_sp_500_stock_daily.volume").alias("volume"), col("finance_silver_sp_500_stock_daily.low").alias("low"), col("finance_silver_sp_500_stock_daily.symbol").alias("symbol"), col("finance_silver_sp_500_stock_daily.date").alias("date"), col("finance_silver_sp_500_stock_daily.close").alias("close"), col("finance_silver_sp_500_stock_daily.ingested_at").alias("ingested_at"))
