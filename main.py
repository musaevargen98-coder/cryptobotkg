
import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from utils.arbitrage import check_opportunities

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🤖 Бот арбитража криптовалют активен!")

async def check(update: Update, context: ContextTypes.DEFAULT_TYPE):
    opportunities = check_opportunities()
    if not opportunities:
        await update.message.reply_text("❌ Нет выгодных возможностей сейчас.")
    else:
        message = "\n".join([f"{o['symbol']} — {o['spread']}%" for o in opportunities])
        await update.message.reply_text(f"💰 Возможности:\n{message}")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("check", check))
app.run_polling()
