import discord
from discord.ext import commands
import asyncio
import random
import os

bot = commands.Bot(command_prefix='!', self_bot=True, help_command=None)

@bot.event
async def on_ready():   
    print(f"✅ Conectado como: {bot.user}")
    print("🚀 Self-bot listo!")
    bot.loop.create_task(enviar_mensajes())

async def enviar_mensajes():
    await bot.wait_until_ready()
    canal_id = 1458895012099264647  # 👈 CAMBIA ESTE NÚMERO POR EL ID DE TU CANAL
    while not bot.is_closed():
        canal = bot.get_channel(canal_id)
        if canal:
            mensajes = [
                "🚀 Mensaje automático desde Railway",
                "📢 Selfbot 24/7 activo",
                "💰 Todo funcionando correctamente",
                "🔥 Mensaje enviado desde la nube"
            ]
            await canal.send(random.choice(mensajes))
            print("✅ Mensaje enviado")
        tiempo = random.randint(300, 600)  # Entre 5 y 10 minutos
        await asyncio.sleep(tiempo)

# Comandos básicos
@bot.command()
async def say(ctx, *, mensaje: str):
    await ctx.message.delete()
    await ctx.send(mensaje)

@bot.command()
async def ayuda(ctx):
    await ctx.send("📋 Comandos: `!say` y `!ayuda`")

# 👇 EL TOKEN SE LEE DESDE LAS VARIABLES DE ENTORNO (NO LO PONGAS AQUÍ)
token = os.getenv("TOKEN")
if not token:
    print("❌ ERROR: No encontré el TOKEN en las variables de entorno")
    exit(1)

bot.run(token)