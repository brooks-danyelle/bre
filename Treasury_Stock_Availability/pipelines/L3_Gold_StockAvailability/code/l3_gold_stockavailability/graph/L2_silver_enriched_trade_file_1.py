from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from l3_gold_stockavailability.config.ConfigStore import *
from l3_gold_stockavailability.udfs import *

def L2_silver_enriched_trade_file_1(spark: SparkSession) -> DataFrame:
    return spark.read.table("`westpac`.`silver`.`enriched_trade_file_1`")
