import discord
from discord.ext import commands
import datetime
import os
import sys
import logging
import pyfiglet
from dotenv import load_dotenv

if sys.platform == "win32":
    import ctypes
    kernel32 = ctypes.windll.kernel32
    kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)

RESET = "\033[0m"

def gradient_red(text):
    length = max(len(text), 1)
    result = ""
    for i, char in enumerate(text):
        t = i / (length - 1) if length > 1 else 0
        r = 255
        g = int(t * 255)
        b = int(t * 255)
        result += f"\033[38;2;{r};{g};{b}m{char}"
    return result + RESET

def print_banner():
    banner = pyfiglet.figlet_format("Zuma.Dev", font="slant")
    for line in banner.splitlines():
        print(gradient_red(line))
    width = 54
    print(gradient_red("=" * width))
    print(gradient_red("  Bot de Sondage Discord  |  v1.0"))
    print(gradient_red("=" * width))
    print()

class GradientFormatter(logging.Formatter):
    def format(self, record):
        msg = super().format(record)
        return gradient_red(msg)

gradient_handler = logging.StreamHandler()
gradient_handler.setFormatter(GradientFormatter('[%(asctime)s] [%(levelname)-8s] %(name)s: %(message)s', datefmt='%Y-%m-%d %H:%M:%S'))

intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True

bot = commands.Bot(command_prefix='!', intents=intents)

active_polls = {}

class PollView(discord.ui.View):
    def __init__(self, poll_id, question, guild_icon_url, timeout=None):
        super().__init__(timeout=timeout)
        self.poll_id = poll_id
        self.question = question
        self.guild_icon_url = guild_icon_url
        self.votes_oui = set()
        self.votes_non = set()

    @discord.ui.button(label="Oui", style=discord.ButtonStyle.secondary, custom_id="vote_oui")
    async def vote_oui(self, interaction: discord.Interaction, button: discord.ui.Button):
        user_id = interaction.user.id

        if user_id in self.votes_non:
            self.votes_non.remove(user_id)

        if user_id in self.votes_oui:
            self.votes_oui.remove(user_id)
        else:
            self.votes_oui.add(user_id)

        await self.update_poll(interaction)

    @discord.ui.button(label="Non", style=discord.ButtonStyle.secondary, custom_id="vote_non")
    async def vote_non(self, interaction: discord.Interaction, button: discord.ui.Button):
        user_id = interaction.user.id

        if user_id in self.votes_oui:
            self.votes_oui.remove(user_id)

        if user_id in self.votes_non:
            self.votes_non.remove(user_id)
        else:
            self.votes_non.add(user_id)

        await self.update_poll(interaction)

    async def update_poll(self, interaction: discord.Interaction):
        total_votes = len(self.votes_oui) + len(self.votes_non)

        if total_votes > 0:
            percentage_oui = int((len(self.votes_oui) / total_votes) * 100)
            percentage_non = int((len(self.votes_non) / total_votes) * 100)
        else:
            percentage_oui = 0
            percentage_non = 0

        embed = discord.Embed(
            title=self.question,
            color=discord.Color.red(),
            timestamp=datetime.datetime.now()
        )

        if self.guild_icon_url:
            embed.set_thumbnail(url=self.guild_icon_url)

        embed.add_field(
            name="Oui",
            value=f"**{len(self.votes_oui)} votes** • **{percentage_oui}%**",
            inline=False
        )

        embed.add_field(
            name="Non",
            value=f"**{len(self.votes_non)} votes** • **{percentage_non}%**",
            inline=False
        )

        embed.set_footer(text=f"{total_votes} votes • Sondage en cours")

        await interaction.response.edit_message(embed=embed, view=self)

@bot.event
async def on_ready():
    print(gradient_red(f'  [+] Connecte    : {bot.user} ({bot.user.id})'))
    print(gradient_red(f'  [+] Commande    : !poll <question>'))
    print(gradient_red('=' * 54))
    print()

# Commande avec prefixe !poll
@bot.command(name='poll')
async def poll_command(ctx, *, question: str):
    poll_id = len(active_polls) + 1
    guild_icon_url = ctx.guild.icon.url if ctx.guild and ctx.guild.icon else None

    embed = discord.Embed(
        title=question,
        color=discord.Color.red(),
        timestamp=datetime.datetime.now()
    )

    if guild_icon_url:
        embed.set_thumbnail(url=guild_icon_url)

    embed.add_field(
        name="Oui",
        value="**0 votes** • **0%**",
        inline=False
    )

    embed.add_field(
        name="Non",
        value="**0 votes** • **0%**",
        inline=False
    )

    embed.set_footer(text="0 votes • Sondage en cours")

    view = PollView(poll_id, question, guild_icon_url)
    active_polls[poll_id] = view

    await ctx.send(embed=embed, view=view)

if __name__ == "__main__":
    load_dotenv()
    TOKEN = os.getenv('DISCORD_TOKEN')

    if not TOKEN:
        print(gradient_red("  [!] Token introuvable. Verifie le fichier .env"))
    else:
        print_banner()
        try:
            bot.run(TOKEN, log_handler=gradient_handler, log_level=logging.INFO)
        except discord.LoginFailure:
            print("Token invalide. Verifie ton token Discord.")
        except Exception as e:
            print(f"Erreur: {e}")
