from setuptools import setup, find_packages
setup(
    name = 'packaged_bree',
    version = '1.0',
    packages = find_packages(include = ('packaged_bree*', )) + ['prophecy_config_instances.packaged_bree'],
    package_dir = {'prophecy_config_instances.packaged_bree' : 'configs/resources/packaged_bree'},
    package_data = {'prophecy_config_instances.packaged_bree' : ['*.json', '*.py', '*.conf']},
    description = 'workflow',
    install_requires = [
'prophecy-libs==2.1.9'],
    entry_points = {
'console_scripts' : [
'main = packaged_bree.pipeline:main'], },
    data_files = [(".prophecy", [".prophecy/workflow.latest.json"])],
    extras_require = {
'test' : ['pytest', 'pytest-html', 'pytest-cov'], }
)
