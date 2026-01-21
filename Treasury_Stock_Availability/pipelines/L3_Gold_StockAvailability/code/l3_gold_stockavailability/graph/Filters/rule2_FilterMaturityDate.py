from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from .config import *
from l3_gold_stockavailability.udfs import *

def rule2_FilterMaturityDate(spark: SparkSession, gov_semi_issuers: DataFrame) -> DataFrame:
    return gov_semi_issuers.filter((col("MATURITY_DATE") >= current_date()))
