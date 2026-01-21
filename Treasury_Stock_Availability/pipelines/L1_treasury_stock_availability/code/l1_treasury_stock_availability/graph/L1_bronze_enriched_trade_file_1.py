from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from l1_treasury_stock_availability.config.ConfigStore import *
from l1_treasury_stock_availability.udfs import *

def L1_bronze_enriched_trade_file_1(spark: SparkSession, in0: DataFrame):
    in0.write.format("delta").mode("overwrite").saveAsTable("`westpac`.`bronze`.`enriched_trade_file_1`")
