from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from .config import *
from l2_tagging.udfs import *

def trade_date_projection(spark: SparkSession, in0: DataFrame) -> DataFrame:
    return in0.select(
        col("deal_id"), 
        col("TRADE_DATE").cast(StringType()).alias("STRING_TRADE_DATE"), 
        col("SETTLEMENT_DATE").cast(StringType()).alias("STRING_SETTLEMENT_DATE"), 
        col("MATURITY_DATE").cast(StringType()).alias("STRING_MATURITY_DATE")
    )
