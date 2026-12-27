from pathlib import Path

import yaml

CONFIG_fILE_PATH: Path = Path("")

def load_config(config_path: Path = CONFIG_fILE_PATH) -> dict:
    with open(config_path) as f:
        return yaml.safe_load(f)


config = load_config()
#raw_data_path = config['paths']['raw_data']
#target_col = config['data']['target_column']
