from l2_tagging.graph.Ruleset_UniformDates.config.Config import SubgraphConfig as Ruleset_UniformDates_Config
from prophecy.config import ConfigBase


class Config(ConfigBase):

    def __init__(self, Ruleset_UniformDates: dict=None, **kwargs):
        self.spark = None
        self.update(Ruleset_UniformDates)

    def update(self, Ruleset_UniformDates: dict={}, **kwargs):
        prophecy_spark = self.spark
        self.Ruleset_UniformDates = self.get_config_object(
            prophecy_spark, 
            Ruleset_UniformDates_Config(prophecy_spark = prophecy_spark), 
            Ruleset_UniformDates, 
            Ruleset_UniformDates_Config
        )
        pass
