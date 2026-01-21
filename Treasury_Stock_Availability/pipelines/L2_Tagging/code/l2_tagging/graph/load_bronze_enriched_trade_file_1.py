from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from l2_tagging.config.ConfigStore import *
from l2_tagging.udfs import *

def load_bronze_enriched_trade_file_1(spark: SparkSession) -> DataFrame:
    return spark.read.table("`westpac`.`bronze`.`enriched_trade_file_1`")
