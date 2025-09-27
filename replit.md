# Overview

This project is a Discord bot that integrates with llama.cpp to provide AI-powered responses in Discord servers. The bot leverages the llama.cpp C/C++ inference engine to run large language models locally and respond to Discord messages. The core architecture consists of a Python Discord bot that executes llama.cpp binaries as subprocesses to generate AI responses using quantized GGUF models.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Core Components

**Discord Bot Layer**: The main application is built using discord.py, providing the interface between Discord messages and the AI inference engine. The bot uses command-based interactions with a configurable prefix and handles message content through Discord intents.

**AI Inference Engine**: The system uses llama.cpp as the underlying inference engine, specifically targeting the `llama-simple` binary for text generation. The bot executes this binary as an async subprocess, passing prompts and configuration parameters for model inference.

**Model Management**: The system expects GGUF format models, specifically configured for a TinyLLama 1.1B Chat model with Q4_K_M quantization. Models are loaded from a local file path and processed through the llama.cpp binary.

**Process Management**: AI inference is handled through asynchronous subprocess execution, allowing the Discord bot to remain responsive while waiting for model outputs. The system captures stdout/stderr from the llama.cpp process for response handling.

## Configuration Architecture

**Model Configuration**: The system uses hardcoded paths for the llama.cpp binary (`./llama.cpp/build/bin/llama-simple`) and model file (`./models/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf`), suggesting a local development setup.

**Inference Parameters**: Response generation uses configurable parameters including max tokens (150), temperature (0.7), top-k (40), top-p (0.9), and repeat penalty (1.1) for controlling output quality and randomness.

**Discord Integration**: The bot uses standard Discord intents with message content enabled, allowing it to read and respond to messages in channels where it has access.

## Build System

**llama.cpp Integration**: The project includes the complete llama.cpp repository as a subcomponent, using CMake as the primary build system. The build process generates multiple executables including the `llama-simple` binary used by the bot.

**Python Dependencies**: The Discord bot requires discord.py for Discord API integration and standard Python libraries for subprocess management and async operations.

**Cross-Platform Support**: The llama.cpp component supports multiple backends (CPU, CUDA, Metal, Vulkan, etc.) and can be compiled for various platforms, though the current bot configuration targets CPU inference.

# External Dependencies

**Discord API**: The bot integrates with Discord's REST and WebSocket APIs through the discord.py library, requiring a bot token for authentication and server access.

**llama.cpp Binary**: The system depends on a locally compiled llama.cpp binary, specifically the `llama-simple` executable that handles model loading and text generation.

**GGUF Model Files**: The AI functionality requires quantized language models in GGUF format, with the current configuration expecting a TinyLLama model file stored locally.

**System Libraries**: The llama.cpp component may require various system libraries depending on the chosen backend (OpenMP, CUDA runtime, Metal framework, etc.).

**Build Tools**: Compilation requires CMake, a C++17 compatible compiler, and optionally accelerated backends' development libraries for GPU inference capabilities.