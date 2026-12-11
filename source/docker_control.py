# open_webui
# unused port mappings

# podman run -d -v open-webui:/app/backend/data -e WEBUI_SECRET_KEY="<no_key>" -e "PORT=8009" --name open_webui --pod pod_tachyon_llm --replace --restart always --network="container:tachyon_llm_litellm_database_1"  ghcr.io/open-webui/open-webui:main

# lite_llm

# WARNING: Running it through sed and "-f -" changes the root from the docker
# yml to the working directory

# LITE_LLM_MASTER_KEY="$(cat secrets/lite_llm_master_key)" LITE_LLM_SALT_KEY="$(cat secrets/lite_llm_salt)" ; sed --expression "s/<litellm_master_key>/${LITE_LLM_MASTER_KEY:?}/" --expression "s/<litellm_salt_key>/${LITE_LLM_SALT_KEY:?}/"  source/lite_llm_docker.yml | podman compose -f - --project-name tachyon_llm --podman-run-args="--replace"  up -d

# litellm compose from web
# curl -sSL https://docs.litellm.ai/docker-compose.yml | docker compose -f - up -d

# opencode 2.0 version
# commands are different

# podman run --detach --name opencode --replace --network="container:tachyon_llm_litellm_database_1" --pod=pod_tachyon_llm -v /local/repos:/local/repos -v opencode_config:/root ghcr.io/anomalyco/opencode:2.0.0 serve --hostname "0.0.0.0" --port 8008

# podman logs opencode | grep password | cut -c "17-" | xclip -selection clipboard

import subprocess
import urllib.request
from pathlib import Path
import os
import sys

import tachyon_library as tyon

# Self-Script Information
script_name = os.path.basename(sys.argv[0])
script_dir_relative = os.path.dirname(sys.argv[0])
script_dir_absolute = os.path.realpath(script_dir_relative)

os.chdir(script_dir_absolute + "/..")

def run_open_webui() -> None:
    # open_webui
    # unused port mappings
    tyon.execute_list([
        "podman", "run",
        "-d",
        "-v", "open-webui:/app/backend/data",
        "-e", "WEBUI_SECRET_KEY=<no_key>",
        "-e", "PORT=8009",
        "--name", "open_webui",
        "--pod", "pod_tachyon_llm",
        "--replace",
        "--restart", "always",
        "--network=container:tachyon_llm_litellm_database_1",
        "ghcr.io/open-webui/open-webui:main",
    ])


def run_lite_llm() -> None:
    # lite_llm
    # WARNING: Running it through sed and "-f -" changes the root from the docker
    # yml to the working directory
    tyon.execute_list([
        "bash", "-c",
        'LITE_LLM_MASTER_KEY="$(cat secrets/lite_llm_master_key)" '
        'LITE_LLM_SALT_KEY="$(cat secrets/lite_llm_salt)" ; '
        'sed --expression "s/<litellm_master_key>/${LITE_LLM_MASTER_KEY:?}/" '
        '--expression "s/<litellm_salt_key>/${LITE_LLM_SALT_KEY:?}/" '
        'source/lite_llm_docker.yml | '
        'podman compose -f - --project-name tachyon_llm --podman-run-args="--replace" up -d',
    ])

def run_opencode() -> None:
    # opencode 2.0 version
    # commands are different
    tyon.execute_list([
        "podman", "run",
        "--detach",
        "--name", "opencode",
        "--replace",
        "--network=container:tachyon_llm_litellm_database_1",
        "--pod=pod_tachyon_llm",
        "-v", "/local/repos:/local/repos",
        "-v", "opencode_config:/root",
        "ghcr.io/anomalyco/opencode:2.0.0",
        "serve",
        "--hostname", "0.0.0.0",
        "--port", "8008",
    ])


def copy_opencode_password() -> None:
    tyon.execute_list([
        "bash", "-c",
        'podman logs opencode | grep password | cut -c "17-" | xclip -selection clipboard',
    ])
