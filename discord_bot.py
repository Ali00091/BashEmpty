#!/usr/bin/env python3
"""
Discord bot that uses llama.cpp for AI responses
"""
import discord
from discord.ext import commands
import subprocess
import asyncio
import os
import tempfile
import json

# Bot configuration
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

# Configuration
LLAMA_BINARY = './llama.cpp/build/bin/llama-simple-chat'
MODEL_PATH = './models/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf'

class LlamaChat:
    def __init__(self):
        self.model_path = MODEL_PATH
        self.binary_path = LLAMA_BINARY
        
    async def generate_response(self, prompt, max_tokens=150):
        """Generate response using llama.cpp"""
        try:
            # Prepare the command
            cmd = [
                self.binary_path,
                '-m', self.model_path,
                '-p', prompt,
                '-n', str(max_tokens),
                '--temp', '0.7',
                '--top-k', '40',
                '--top-p', '0.9',
                '--repeat-penalty', '1.1'
            ]
            
            # Run llama.cpp
            process = await asyncio.create_subprocess_exec(
                *cmd,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE
            )
            
            stdout, stderr = await process.communicate()
            
            if process.returncode == 0:
                response = stdout.decode('utf-8').strip()
                # Clean up the response by removing the input prompt
                if prompt in response:
                    response = response.replace(prompt, '').strip()
                return response[:1900]  # Discord message limit
            else:
                print(f"Error running llama: {stderr.decode('utf-8')}")
                return "Sorry, I encountered an error generating a response."
                
        except Exception as e:
            print(f"Exception in generate_response: {e}")
            return "Sorry, I'm having trouble right now."

# Initialize llama chat
llama_chat = LlamaChat()

@bot.event
async def on_ready():
    print(f'{bot.user} has connected to Discord!')
    print(f'Model path: {MODEL_PATH}')
    print(f'Binary path: {LLAMA_BINARY}')
    
    # Test if llama binary exists
    if not os.path.exists(LLAMA_BINARY):
        print(f"WARNING: Llama binary not found at {LLAMA_BINARY}")
    if not os.path.exists(MODEL_PATH):
        print(f"WARNING: Model not found at {MODEL_PATH}")

@bot.command(name='ask')
async def ask_command(ctx, *, question):
    """Ask the AI a question"""
    async with ctx.typing():
        response = await llama_chat.generate_response(question)
        await ctx.reply(response)

@bot.command(name='chat')
async def chat_command(ctx, *, message):
    """Chat with the AI"""
    async with ctx.typing():
        prompt = f"Human: {message}\nAssistant:"
        response = await llama_chat.generate_response(prompt)
        await ctx.reply(response)

@bot.command(name='help_bot')
async def help_bot(ctx):
    """Show bot commands"""
    embed = discord.Embed(title="AI Bot Commands", color=0x00ff00)
    embed.add_field(name="!ask <question>", value="Ask the AI a question", inline=False)
    embed.add_field(name="!chat <message>", value="Have a conversation with the AI", inline=False)
    embed.add_field(name="!help_bot", value="Show this help message", inline=False)
    await ctx.send(embed=embed)

@bot.event
async def on_message(message):
    # Don't respond to bot's own messages
    if message.author == bot.user:
        return
    
    # Process commands
    await bot.process_commands(message)

def main():
    # Check for bot token
    token = os.getenv('DISCORD_BOT_TOKEN')
    if not token:
        print("ERROR: DISCORD_BOT_TOKEN environment variable not set!")
        print("Please set your Discord bot token:")
        print("export DISCORD_BOT_TOKEN='your_bot_token_here'")
        return
    
    # Start the bot
    try:
        bot.run(token)
    except Exception as e:
        print(f"Error starting bot: {e}")

if __name__ == "__main__":
    main()