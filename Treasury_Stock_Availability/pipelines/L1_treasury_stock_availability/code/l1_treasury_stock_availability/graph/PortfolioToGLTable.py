from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from prophecy.utils import *
from prophecy.libs import typed_lit
from l1_treasury_stock_availability.config.ConfigStore import *
from l1_treasury_stock_availability.udfs import *

def PortfolioToGLTable(spark: SparkSession) -> DataFrame:
    return spark.read.table("`westpac`.`raw`.`portfolio_to_gl`")
