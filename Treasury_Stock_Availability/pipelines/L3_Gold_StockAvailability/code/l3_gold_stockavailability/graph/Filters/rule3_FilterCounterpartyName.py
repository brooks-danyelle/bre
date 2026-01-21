from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from .config import *
from l3_gold_stockavailability.udfs import *

def rule3_FilterCounterpartyName(spark: SparkSession, in0: DataFrame) -> DataFrame:
    return in0.filter(col("COUNTERPARTY_NAME").contains(lit("Ext")))
