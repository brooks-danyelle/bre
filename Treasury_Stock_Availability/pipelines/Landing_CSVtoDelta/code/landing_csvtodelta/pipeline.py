from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from landing_csvtodelta.config.ConfigStore import *
from landing_csvtodelta.udfs import *
from prophecy.utils import *
from landing_csvtodelta.graph import *

def pipeline(spark: SparkSession) -> None:
    df_trade_file_1 = trade_file_1(spark)
    L0_raw_trade_file_1(spark, df_trade_file_1)
    df_trade_file_2 = trade_file_2(spark)
    L0_raw_trade_file_2(spark, df_trade_file_2)
    df_securities_list = securities_list(spark)
    L0_raw_securities_list(spark, df_securities_list)

def main():
    spark = SparkSession.builder\
                .config("spark.default.parallelism", "4")\
                .config("spark.sql.legacy.allowUntypedScalaUDF", "true")\
                .enableHiveSupport()\
                .appName("Landing_CSVtoDelta")\
                .getOrCreate()
    Utils.initializeFromArgs(spark, parse_args())
    spark.conf.set("prophecy.metadata.pipeline.uri", "pipelines/Landing_CSVtoDelta")
    registerUDFs(spark)
    
    MetricsCollector.instrument(spark = spark, pipelineId = "pipelines/Landing_CSVtoDelta", config = Config)(pipeline)

if __name__ == "__main__":
    main()
