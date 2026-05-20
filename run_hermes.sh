#!/bin/bash
while true; do
    cd /home/tsukii0607/.hermes/hermes-agent
    ./venv/bin/python3 -m hermes_chat_loop >> ~/.hermes/logs/hermes.log 2>&1
    echo "Hermes died, restarting in 5s..." >> ~/.hermes/logs/hermes.log
    sleep 5
done
