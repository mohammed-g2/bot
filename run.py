import os
import asyncio
from telegram.ext import ApplicationBuilder
from config import configure
from app import create_app


config_map = configure()
telegram_app = ApplicationBuilder().token(config_map['TOKEN']).build()


async def setup_bot():
  await telegram_app.initialize()
  await telegram_app.start()
  # start JobQueue if there is any
  if telegram_app.job_queue:
    await telegram_app.job_queue.start()

if 'PYTHONANYWHERE_DOMAIN' in os.environ or config_map['ENV'] == 'development':
  loop = asyncio.get_event_loop()
  loop.run_until_complete(setup_bot())

app = create_app(config_map, telegram_app)


if __name__ == "__main__":
  if 'PYTHONANYWHERE_DOMAIN' in os.environ:
    pass
  else:
    # Start Polling (Local testing mode)
    print('Running in Local Polling mode...')
    telegram_app.run_polling()
