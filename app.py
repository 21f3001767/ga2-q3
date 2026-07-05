import yaml
from dotenv import load_dotenv
import os
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def to_bool(value):
    return str(value).lower() in [
        "true",
        "1",
        "yes",
        "on"
    ]

def get_effective_config():
    config = {
        "port": 8000,
        "workers": 1,
        "debug": False,
        "log_level": "info",
        "api_key": "default-secret-000"
    }

    with open("config.development.yaml") as f:
        yaml_config = yaml.safe_load(f)

    config.update(yaml_config)

    load_dotenv()

    env_config = {}

    if os.getenv("NUM_WORKERS"):
        env_config["workers"] = os.getenv("NUM_WORKERS")

    if os.getenv("APP_DEBUG"):
        env_config["debug"] = os.getenv("APP_DEBUG")

    if os.getenv("APP_LOG_LEVEL"):
        env_config["log_level"] = os.getenv("APP_LOG_LEVEL")

    if os.getenv("APP_API_KEY"):
        env_config["api_key"] = os.getenv("APP_API_KEY")

    config.update(env_config)

    os_config = {}

    if os.getenv("APP_PORT"):
        os_config["port"] = os.getenv("APP_PORT")

    if os.getenv("APP_WORKERS"):
        os_config["workers"] = os.getenv("APP_WORKERS")

    if os.getenv("APP_DEBUG"):
        os_config["debug"] = os.getenv("APP_DEBUG")

    if os.getenv("APP_LOG_LEVEL"):
        os_config["log_level"] = os.getenv("APP_LOG_LEVEL")

    if os.getenv("APP_API_KEY"):
        os_config["api_key"] = os.getenv("APP_API_KEY")

    config.update(os_config)


    config["port"] = int(config["port"])
    config["workers"] = int(config["workers"])
    config["debug"] = to_bool(config["debug"])
    config["log_level"] = str(config["log_level"])
    config["api_key"] = str(config["api_key"])
    return config

@app.get("/effective-config")
def effective_config(set: list[str] = Query(default=[])):
    config = get_effective_config()
    cli = {}

    for item in set:
        if "=" not in item:
            continue

        key, value = item.split("=", 1)
        cli[key] = value

    config.update(cli)
    config["port"] = int(config["port"])
    config["workers"] = int(config["workers"])
    config["debug"] = to_bool(config["debug"])
    config["log_level"] = str(config["log_level"])
    config["api_key"] = "****"
    return config

