from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from l2_tagging.config.ConfigStore import *
from l2_tagging.udfs import *

def L2_silver_enriched_trade_file_1_1(spark: SparkSession, reformatted_deals: DataFrame):
    reformatted_deals.write\
        .format("delta")\
        .option("mergeSchema", True)\
        .option("overwriteSchema", True)\
        .mode("overwrite")\
        .saveAsTable("`westpac`.`silver`.`enriched_trade_file_1`")
