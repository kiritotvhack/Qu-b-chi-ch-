import discord
import os
from discord.ext import commands
from keep_alive import keep_alive

# Cấu hình bot
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Đã đăng nhập: {bot.user}')
    # Đổi trạng thái hiển thị của bot
    await bot.change_presence(activity=discord.Game(name="Render 24/7"))

@bot.command()
async def hello(ctx):
    await ctx.send(f'Xin chào {ctx.author.mention}, tôi đang chạy trên Render!')

# Bật web server ảo
keep_alive()

# Chạy bot bằng Token lấy từ biến môi trường
try:
    token = os.getenv("DISCORD_TOKEN")
    if token == "":
        print("Lỗi: Chưa tìm thấy Token")
    else:
        bot.run(token)
except Exception as e:
    print(f"Lỗi khởi động: {e}")