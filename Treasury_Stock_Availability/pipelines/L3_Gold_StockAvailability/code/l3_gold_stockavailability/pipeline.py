from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from l3_gold_stockavailability.config.ConfigStore import *
from l3_gold_stockavailability.udfs import *
from prophecy.utils import *
from l3_gold_stockavailability.graph import *

def pipeline(spark: SparkSession) -> None:
    df_L2_silver_enriched_trade_file_1 = L2_silver_enriched_trade_file_1(spark)
    df_Filters = Filters(spark, Config.Filters, df_L2_silver_enriched_trade_file_1)
    df_total_aud_long_position_available = total_aud_long_position_available(spark, df_Filters)
    L3_gold_stock_availability(spark, df_total_aud_long_position_available)

def main():
    spark = SparkSession.builder\
                .config("spark.default.parallelism", "4")\
                .config("spark.sql.legacy.allowUntypedScalaUDF", "true")\
                .enableHiveSupport()\
                .appName("L3_Gold_StockAvailability")\
                .getOrCreate()
    Utils.initializeFromArgs(spark, parse_args())
    spark.conf.set("prophecy.metadata.pipeline.uri", "pipelines/L3_Gold_StockAvailability")
    registerUDFs(spark)
    
    MetricsCollector.instrument(spark = spark, pipelineId = "pipelines/L3_Gold_StockAvailability", config = Config)(
        pipeline
    )

if __name__ == "__main__":
    main()
