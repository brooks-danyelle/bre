from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from l2_tagging.config.ConfigStore import *
from l2_tagging.udfs import *

def add_rule_exclude_flag(spark: SparkSession, in0: DataFrame) -> DataFrame:
    return in0.withColumn(get_alias(Rule7_ExcludeFlag()), Rule7_ExcludeFlag())
