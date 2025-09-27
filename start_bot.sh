#!/bin/bash

# Discord Bot with Llama.cpp Startup Script

echo "Starting Discord Bot with Llama.cpp..."

# Check if model exists
if [ ! -f "./models/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf" ]; then
    echo "ERROR: Model file not found!"
    exit 1
fi

# Check if llama binary exists
if [ ! -f "./llama.cpp/build/bin/llama-simple-chat" ]; then
    echo "ERROR: Llama binary not found!"
    exit 1
fi

# Check if Discord token is set
if [ -z "$DISCORD_BOT_TOKEN" ]; then
    echo "ERROR: DISCORD_BOT_TOKEN environment variable not set!"
    echo "Please set your Discord bot token:"
    echo "export DISCORD_BOT_TOKEN='your_bot_token_here'"
    exit 1
fi

echo "All dependencies found. Starting bot..."
python3 discord_bot.py