"""
Main entry point for Telegram Defikobi Bot
"""
import logging
from telegram.ext import Application, CommandHandler, CallbackQueryHandler
from config import TELEGRAM_BOT_TOKEN, DEBUG
from utils.logger import setup_logger
from database.db import init_db
from handlers.commands import start, help_command, status, stats, settings
from handlers.callbacks import button_callback, error_handler
from blockchain.web3_utils import initialize_web3
from config import WEB3_PROVIDER_URL

# Setup logger
logger = setup_logger(__name__)

def main():
    """Start the bot"""
    try:
        logger.info("Starting Telegram Defikobi Bot...")
        
        # Initialize database
        logger.info("Initializing database...")
        init_db()
        
        # Initialize Web3 (optional)
        logger.info("Initializing Web3...")
        initialize_web3(WEB3_PROVIDER_URL)
        
        # Create application
        application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()
        
        # Add command handlers
        logger.info("Registering command handlers...")
        application.add_handler(CommandHandler("start", start))
        application.add_handler(CommandHandler("help", help_command))
        application.add_handler(CommandHandler("status", status))
        application.add_handler(CommandHandler("stats", stats))
        application.add_handler(CommandHandler("settings", settings))
        
        # Add callback handlers
        logger.info("Registering callback handlers...")
        application.add_handler(CallbackQueryHandler(button_callback))
        
        # Add error handler
        application.add_error_handler(error_handler)
        
        logger.info("Bot started successfully ✨")
        logger.info(f"Debug mode: {DEBUG}")
        
        # Start bot
        application.run_polling(allowed_updates=["message", "callback_query"])
        
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        raise

if __name__ == "__main__":
    main()
