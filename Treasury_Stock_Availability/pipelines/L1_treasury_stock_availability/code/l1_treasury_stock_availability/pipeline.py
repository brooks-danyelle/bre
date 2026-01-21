from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from l1_treasury_stock_availability.config.ConfigStore import *
from l1_treasury_stock_availability.udfs import *
from prophecy.utils import *
from l1_treasury_stock_availability.graph import *

def pipeline(spark: SparkSession) -> None:
    df_PortfolioToGLTable = PortfolioToGLTable(spark)
    create_portfolio_to_gl_lookup(spark, df_PortfolioToGLTable)
    df_trade_file_2 = trade_file_2(spark)
    df_trade_file_2_enriched = trade_file_2_enriched(spark, df_trade_file_2)
    df_trade_file_1 = trade_file_1(spark)
    df_join_by_deal_id = join_by_deal_id(spark, df_trade_file_1, df_trade_file_2_enriched)
    df_securities_list = securities_list(spark)
    df_join_by_security_id = join_by_security_id(spark, df_join_by_deal_id, df_securities_list)
    df_reformatted_data = reformatted_data(spark, df_join_by_security_id)
    df_apply_rules = apply_rules(spark, df_reformatted_data)
    L1_bronze_enriched_trade_file_1(spark, df_apply_rules)

def main():
    spark = SparkSession.builder\
                .config("spark.default.parallelism", "4")\
                .config("spark.sql.legacy.allowUntypedScalaUDF", "true")\
                .enableHiveSupport()\
                .appName("L1_treasury_stock_availability")\
                .getOrCreate()
    Utils.initializeFromArgs(spark, parse_args())
    spark.conf.set("prophecy.metadata.pipeline.uri", "pipelines/L1_treasury_stock_availability")
    registerUDFs(spark)
    
    MetricsCollector.instrument(spark = spark, pipelineId = "pipelines/L1_treasury_stock_availability", config = Config)(
        pipeline
    )

if __name__ == "__main__":
    main()
