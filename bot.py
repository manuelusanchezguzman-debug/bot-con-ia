import discord, asyncio, random
from discord.ext import commands
from google import genai
from google.genai import types
from dotenv import load_dotenv
import os

load_dotenv()
DIASCORD_TOKEN = os.getenv('DISCORD_TOKEN')
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')


intents = discord.Intents.default()

intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)


@bot.command()
async def inicio(ctx):
    await ctx.send(f'{bot.user} en linea')



@bot.command()
async def suma (ctx, num1: int, num2: int):
    resultado = num1 + num2
    await ctx.send(f'El resultado de la suma es: {resultado}')




@bot.command()
async def ppt(ctx):
    opciones = ['piedra', 'papel', 'tijera']
    gana = {"piedra": "tijera", "papel": "piedra", "tijera": "papel"}
    victorias = 0
    derrotas = 0
    empates = 0

    await ctx.send("Pieda, Papel o Tijera, Escribe tu elección:")

    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel


    while True:
        try:
            msg = await bot.wait_for('message', check=check, timeout=120.0)
        except asyncio.TimeoutError:
            await ctx.send("Tiempo de espera agotado. Juego terminado.")
            break

        jugada = msg.content.lower()
        if jugada == 'salir':
            await ctx.send("Juego terminado.")
            break


        bot_jugada = random.choice(opciones)


        if jugada == bot_jugada:
            resultado = "Empate"
            empates += 1
            await ctx.send(f"Empate! Ambos eligieron {jugada}.")


        elif gana[jugada] == bot_jugada:
            resultado = "Ganaste"
            victorias += 1
            await ctx.send(f"Ganaste! {jugada} vence a {bot_jugada}.")


        else:
            resultado = "Perdiste"
            derrotas += 1
            await ctx.send(f"Perdiste! {bot_jugada} vence a {jugada}.")


        if jugada not in opciones:
            await ctx.send("Opción inválida. Por favor, elige piedra, papel o tijera.")
            continue

        await ctx.send(f"El bot a elegido: {bot_jugada} \n El resultado es:{resultado}")



        await ctx.send(f"Los marcadores actuales son:")
        await ctx.send(f"Victorias: {victorias}")
        await ctx.send(f"Derrotas: {derrotas}")
        await ctx.send(f"Empates: {empates}")

    
        
@bot.command()
async def ia(ctx,*,pregunta):

    await ctx.send("Procesando tu pregunta...")
    client = genai.Client(api_key=GEMINI_API_KEY)

    contenido = [pregunta]
    for imagen in ctx.message.attachments:
        if imagen.content_type and imagen.content_type.startswith('image/'):
            datos = await imagen.read()
            contenido.append(
                types.Part.from_bytes(data=datos, mime_type=imagen.content_type)
            )
    interaction = client.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents = contenido
    )
    respuesta = interaction.text
    for i in range (0, len (respuesta), 2000):
        await ctx.send(respuesta[i:i+2000])



bot.run(DIASCORD_TOKEN)


