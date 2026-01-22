from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from packaged_bree.config.ConfigStore import *
from packaged_bree.functions import *

def finance_silver_sp_500_stock_daily(spark: SparkSession) -> DataFrame:
    return spark.read.table("`danyelle`.`finance`.`silver_sp_500_stock_daily`")
