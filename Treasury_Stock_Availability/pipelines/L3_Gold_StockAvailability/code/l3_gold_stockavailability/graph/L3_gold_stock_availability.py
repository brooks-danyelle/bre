from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from l3_gold_stockavailability.config.ConfigStore import *
from l3_gold_stockavailability.udfs import *

def L3_gold_stock_availability(spark: SparkSession, total_aud_long_position_available: DataFrame):
    total_aud_long_position_available.write\
        .format("delta")\
        .option("mergeSchema", True)\
        .option("overwriteSchema", True)\
        .mode("overwrite")\
        .saveAsTable("`westpac`.`gold`.`stock_availability`")
