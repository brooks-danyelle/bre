from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from packaged_bree.config.ConfigStore import *
from packaged_bree.functions import *
from prophecy.utils import *
from packaged_bree.graph import *

def pipeline(spark: SparkSession) -> None:
    df_finance_silver_sp_500_stock_daily = finance_silver_sp_500_stock_daily(spark)
    df_finance_sp_500_companies = finance_sp_500_companies(spark)
    df_by_symbol = by_symbol(spark, df_finance_silver_sp_500_stock_daily, df_finance_sp_500_companies)
    df_apply_tech_subsector_class = apply_tech_subsector_class(spark, df_by_symbol)

def main():
    spark = SparkSession.builder.enableHiveSupport().appName("packaged_bree").getOrCreate()
    Utils.initializeFromArgs(spark, parse_args())
    spark.conf.set("prophecy.metadata.pipeline.uri", "pipelines/packaged_bree")
    spark.conf.set("spark.default.parallelism", "4")
    spark.conf.set("spark.sql.legacy.allowUntypedScalaUDF", "true")
    registerUDFs(spark)
    
    MetricsCollector.instrument(spark = spark, pipelineId = "pipelines/packaged_bree", config = Config)(pipeline)

if __name__ == "__main__":
    main()
