from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from l2_tagging.udfs import *
from . import *
from .config import *

def Ruleset_UniformDates(spark: SparkSession, subgraph_config: SubgraphConfig, in0: DataFrame) -> DataFrame:
    Config.update(subgraph_config)
    df_convert_int_to_date_1 = convert_int_to_date_1(spark, subgraph_config.convert_int_to_date_1, in0)
    df_remove_trade_date_1 = remove_trade_date_1(spark, in0)
    df_join_deals_and_securities_1 = join_deals_and_securities_1(
        spark, 
        df_convert_int_to_date_1, 
        df_remove_trade_date_1
    )
    df_reformatted_join_deals_and_securities_1 = reformatted_join_deals_and_securities_1(
        spark, 
        df_join_deals_and_securities_1
    )
    subgraph_config.update(Config)

    return df_reformatted_join_deals_and_securities_1
