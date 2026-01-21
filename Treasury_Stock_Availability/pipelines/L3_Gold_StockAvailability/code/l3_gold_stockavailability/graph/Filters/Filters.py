from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from l3_gold_stockavailability.udfs import *
from . import *
from .config import *

def Filters(spark: SparkSession, subgraph_config: SubgraphConfig, in0: DataFrame) -> DataFrame:
    Config.update(subgraph_config)
    df_rule1_FilterIssuerType = rule1_FilterIssuerType(spark, in0)
    df_rule2_FilterMaturityDate = rule2_FilterMaturityDate(spark, df_rule1_FilterIssuerType)
    df_rule3_FilterCounterpartyName = rule3_FilterCounterpartyName(spark, df_rule2_FilterMaturityDate)
    subgraph_config.update(Config)

    return df_rule3_FilterCounterpartyName
