import discord
import random
import time

jogar_oq = ["Roblox", "Minecraft", "Terraria", "CS"]


# A variável intents armazena as permissões do bot
intents = discord.Intents.default()
# Ativar a permissão para ler o conteúdo das mensagens
intents.message_content = True
# Criar um bot e passar as permissões
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'Controlando {client.user}...')

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    elif message.content.startswith("cara ou coroa"):
            resultado = random.choice(["Cara", "Coroa"])
            await message.channel.send(resultado)        
    elif message.content.startswith("rero"):
        await message.channel.send("https://tenor.com/view/jojos-bizarre-adventure-jjba-jojo-kakyoin-kakyoin-rero-gif-10038716846215465341")
    elif message.content.startswith("kk"):
        await message.channel.send("Ta rindo do que? 😡")
    elif message.content.startswith('bora jogar oq'):
        escolhe_jogo = random.choice(jogar_oq)
        await message.channel.send(escolhe_jogo)
    elif message.content.startswith('d20'):
        numero_d20 = random.randint(1, 20)
        await message.channel.send(numero_d20)
    elif message.content.startswith('JOJO REFERENCE'):
        await message.channel.send("https://tenor.com/view/jojo-jojo-reference-oh-shit-boi-is-this-a-motherfucking-jojos-reference-gif-17147476")
    elif message.content.startswith('dixcupa'):
        await message.channel.send("🥺")
    elif message.content.startswith('rapaz'):
        await message.channel.send("😏")
    else:
        await message.channel.send("")

client.run("")
