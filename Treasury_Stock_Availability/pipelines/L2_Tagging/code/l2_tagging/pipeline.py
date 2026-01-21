from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from l2_tagging.config.ConfigStore import *
from l2_tagging.udfs import *
from prophecy.utils import *
from l2_tagging.graph import *

def pipeline(spark: SparkSession) -> None:
    df_ExchangeRateTable = ExchangeRateTable(spark)
    create_exchange_rate_lookup(spark, df_ExchangeRateTable)
    df_load_bronze_enriched_trade_file_1 = load_bronze_enriched_trade_file_1(spark)
    df_add_rule_exclude_flag = add_rule_exclude_flag(spark, df_load_bronze_enriched_trade_file_1)
    df_apply_exchange_rates = apply_exchange_rates(spark, df_add_rule_exclude_flag)
    df_Ruleset_UniformDates = Ruleset_UniformDates(spark, Config.Ruleset_UniformDates, df_apply_exchange_rates)
    L2_silver_enriched_trade_file_1_1(spark, df_Ruleset_UniformDates)

def main():
    spark = SparkSession.builder\
                .config("spark.default.parallelism", "4")\
                .config("spark.sql.legacy.allowUntypedScalaUDF", "true")\
                .enableHiveSupport()\
                .appName("L2_Tagging")\
                .getOrCreate()
    Utils.initializeFromArgs(spark, parse_args())
    spark.conf.set("prophecy.metadata.pipeline.uri", "pipelines/L2_Tagging")
    registerUDFs(spark)
    
    MetricsCollector.instrument(spark = spark, pipelineId = "pipelines/L2_Tagging", config = Config)(pipeline)

if __name__ == "__main__":
    main()
