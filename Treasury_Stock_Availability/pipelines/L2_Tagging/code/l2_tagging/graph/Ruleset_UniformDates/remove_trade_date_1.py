from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from .config import *
from l2_tagging.udfs import *

def remove_trade_date_1(spark: SparkSession, in0: DataFrame) -> DataFrame:
    df1 = in0.drop("TRADE_DATE")
    df2 = df1.drop("SETTLEMENT_DATE")

    return df2.drop("MATURITY_DATE")
