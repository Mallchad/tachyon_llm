# open_webui
# unused port mappings

podman run -d -v open-webui:/app/backend/data -e WEBUI_SECRET_KEY="<no_key>" -e "PORT=8080" --name open_webui --pod pod_tachyon_llm --replace --restart always --network="container:tachyon_llm_litellm_database_1"  ghcr.io/open-webui/open-webui:main

# lite_llm

# WARNING: Running it through sed and "-f -" changes the root from the docker
# yml to the working directory

LITE_LLM_MASTER_KEY="$(cat secrets/lite_llm_master_key)" LITE_LLM_SALT_KEY="$(cat secrets/lite_llm_salt)" ; sed --expression "s/<litellm_master_key>/${LITE_LLM_MASTER_KEY:?}/" --expression "s/<litellm_salt_key>/${LITE_LLM_SALT_KEY:?}/"  source/lite_llm_docker.yml | podman compose -f - --project-name tachyon_llm --podman-run-args="--replace"  up -d

# litellm compose from web
curl -sSL https://docs.litellm.ai/docker-compose.yml | docker compose -f - up -d

# opencode 2.0 version
# commands are different

podman run --detach --name opencode --replace --network="container:tachyon_llm_litellm_database_1" --pod=pod_tachyon_llm -v /local/repos:/local/repos -v opencode_config:/home/mallchad ghcr.io/anomalyco/opencode:2.0.0 serve --hostname "0.0.0.0" --port 8008

podman logs opencode | grep password | cut -c "17-" | xclip -selection clipboard
