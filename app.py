import os
import asyncio
from flask import Flask, request
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from config import configure

def create_app():
  app = Flask(__name__)
  config_map = configure()
  app.config.from_mapping(config_map)
  
  telegram_app = ApplicationBuilder().token(app.config['TOKEN']).build()
  
  # standard telegram handler
  async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('Hello flask bot!')
  telegram_app.add_handler(CommandHandler('start', start))
  
  @app.route(f'/{ app.config["TOKEN"] }', methods=['POST'])
  def webhook():
    # convert flask request to telegram update object
    update = Update.de_json(request.get_json(force=True), telegram_app.bot)
    
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(telegram_app.process_update(update))
    
    return 'OK', 200
  
  @app.route('/stats')
  def show_stats():
    return 'Bot is running'
    
  return app
