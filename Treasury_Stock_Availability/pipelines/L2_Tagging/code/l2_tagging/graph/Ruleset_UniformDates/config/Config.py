from l2_tagging.graph.Ruleset_UniformDates.convert_int_to_date_1.config.Config import (
    SubgraphConfig as convert_int_to_date_1_Config
)
from prophecy.config import ConfigBase


class SubgraphConfig(ConfigBase):

    def __init__(self, prophecy_spark=None, convert_int_to_date_1: dict={}, **kwargs):
        self.convert_int_to_date_1 = self.get_config_object(
            prophecy_spark, 
            convert_int_to_date_1_Config(prophecy_spark = prophecy_spark), 
            convert_int_to_date_1, 
            convert_int_to_date_1_Config
        )
        pass

    def update(self, updated_config):
        self.convert_int_to_date_1 = updated_config.convert_int_to_date_1
        pass

Config = SubgraphConfig()
