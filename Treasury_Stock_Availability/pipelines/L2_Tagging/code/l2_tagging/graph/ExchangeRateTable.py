from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from l2_tagging.config.ConfigStore import *
from l2_tagging.udfs import *

def ExchangeRateTable(spark: SparkSession) -> DataFrame:
    return spark.read.table("`westpac`.`raw`.`exchange_rate_table`")
