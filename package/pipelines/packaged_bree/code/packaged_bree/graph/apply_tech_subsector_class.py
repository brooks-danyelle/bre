from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from packaged_bree.config.ConfigStore import *
from packaged_bree.functions import *

def apply_tech_subsector_class(spark: SparkSession, in0: DataFrame) -> DataFrame:
    return add_rule(in0, tech_subsector_class())
