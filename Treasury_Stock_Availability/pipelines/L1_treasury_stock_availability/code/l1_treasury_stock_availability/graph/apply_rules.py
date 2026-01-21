from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from l1_treasury_stock_availability.config.ConfigStore import *
from l1_treasury_stock_availability.udfs import *

def apply_rules(spark: SparkSession, in0: DataFrame) -> DataFrame:
    return in0\
        .withColumn(get_alias(Rule1_ParseMaturityDate()), Rule1_ParseMaturityDate())\
        .withColumn(get_alias(Rule2_DefaultLocation()), Rule2_DefaultLocation())\
        .withColumn(get_alias(Rule3_DefaultGL_Level_1()), Rule3_DefaultGL_Level_1())\
        .withColumn(get_alias(Rule4_DefaultGL_Level_2()), Rule4_DefaultGL_Level_2())\
        .withColumn(get_alias(Rule5_DefaultGL_Level_3()), Rule5_DefaultGL_Level_3())\
        .withColumn(get_alias(Rule6_ParseCouponRate()), Rule6_ParseCouponRate())
