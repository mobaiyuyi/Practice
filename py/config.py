import yaml
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
#得到该py文件绝对路径
config_path = BASE_DIR.parent.parent / "config.yaml"

with open(config_path,'r',encoding='utf-8') as f:
    config = yaml.safe_load(f)
data_path = config['data_path']