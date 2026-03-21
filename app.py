import os
import asyncio
from werkzeug.utils import secure_filename
from flask import Flask, request, abort
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from config import configure, allowed_file, decode_timed_token


config_map = configure()
telegram_app = ApplicationBuilder().token(config_map['TOKEN']).build()

def create_app():
  app = Flask(__name__)
  app.config.from_mapping(config_map)
  
  @app.errorhandler(404)
  def page_not_found(e):
    return 'Page Not Found', 404
  
  @app.errorhandler(400)
  def bad_request(e):
    return 'Bad Request', 400
  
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
  
  
  @app.route(f'/upload/<token>', methods=['POST'])
  def upload(token):
    try:
      token = decode_timed_token(app.config['SECRET_KEY'], token)
    except Exception:
      abort(404)

    if 'xml-upload' not in request.files:
      abort(400)

    file = request.files['xml-upload']
    if file.filename == '':
      abort(400)
    
    if not allowed_file(file.filename, app.config['ALLOWED_EXTENSIONS']):
      abort(400)
    
    if file:
      filename = secure_filename(file.filename)
      file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
      return 'OK', 200
    
    abort(400)
    
  return app
