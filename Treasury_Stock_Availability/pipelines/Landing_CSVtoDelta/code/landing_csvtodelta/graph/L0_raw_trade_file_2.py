from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from landing_csvtodelta.config.ConfigStore import *
from landing_csvtodelta.udfs import *

def L0_raw_trade_file_2(spark: SparkSession, in0: DataFrame):
    in0.write.format("delta").mode("overwrite").saveAsTable("`westpac`.`raw`.`trade_file_2`")
