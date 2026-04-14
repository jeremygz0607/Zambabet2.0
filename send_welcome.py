#!/usr/bin/env python3
"""
One-off script to send and pin the Welcome message in both Telegram channels.
CHANGE 12: Pinned welcome message for onboarding.

Usage: python send_welcome.py

Requires: .env with primary and secondary Telegram credentials/channel IDs.
Bot must be admin in the channel to pin messages.
"""
import logging

import config
import telegram_service

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger(__name__)


def main():
    if not config.TELEGRAM_ENABLED:
        logger.error("Telegram not configured. Set TELEGRAM_BOT_TOKEN and TELEGRAM_CHANNEL_ID in .env")
        return 1
    if not config.TELEGRAM_ENABLED_2:
        logger.error("Secondary Telegram not configured. Set TELEGRAM_BOT_TOKEN_2 and TELEGRAM_CHANNEL_ID_2 in .env")
        return 1
    if not config.AFFILIATE_LINK:
        logger.warning("AFFILIATE_LINK not set. Using default app.sinalgpt.ai link.")
    if not config.AFFILIATE_LINK_2:
        logger.warning("AFFILIATE_LINK_2 not set. Secondary will fallback to default affiliate URL.")
    telegram_service.init()
    if telegram_service.send_and_pin_welcome_message():
        logger.info("Welcome message sent and pinned successfully in primary and secondary channels.")
        return 0
    logger.error("Failed to send or pin welcome message in one or both channels.")
    return 1


if __name__ == "__main__":
    exit(main())
