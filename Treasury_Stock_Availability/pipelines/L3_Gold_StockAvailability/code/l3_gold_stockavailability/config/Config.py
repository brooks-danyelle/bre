from l3_gold_stockavailability.graph.Filters.config.Config import SubgraphConfig as Filters_Config
from prophecy.config import ConfigBase


class Config(ConfigBase):

    def __init__(self, Filters: dict=None, **kwargs):
        self.spark = None
        self.update(Filters)

    def update(self, Filters: dict={}, **kwargs):
        prophecy_spark = self.spark
        self.Filters = self.get_config_object(
            prophecy_spark, 
            Filters_Config(prophecy_spark = prophecy_spark), 
            Filters, 
            Filters_Config
        )
        pass
