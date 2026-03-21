import os
from app import create_app


app = create_app()


if __name__ == "__main__":
  if 'PYTHONANYWHERE_DOMAIN' in os.environ:
    pass
  else:
    from app import telegram_app
    # Start Polling (Local testing mode)
    print('Running in Local Polling mode...')
    telegram_app.run_polling()
