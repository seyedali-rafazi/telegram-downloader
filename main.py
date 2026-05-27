# main.py

import asyncio
import logging
import os
import time

from dotenv import load_dotenv

from telegram.ext import (
    ApplicationBuilder,
    ContextTypes,
)

from handlers import register_all_handlers

from core.database import init_db

from services.http_client import (
    init_http_session,
    close_http_session,
)

from services.playwright_browser_manager import get_browser_manager
from services.chromium_maintenance import chromium_maintenance_loop
from services.hourly_monitoring import (
    send_hourly_monitoring_report,
    seconds_until_next_hour_tehran,
)

load_dotenv()

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN") or os.getenv("BOT_TOKEN")
WEBHOOK_BASE_URL = os.getenv("WEBHOOK_URL") or os.getenv("TELEGRAM_WEBHOOK_URL")
LISTEN_PORT = os.getenv("PORT") or os.getenv("TELEGRAM_LISTENING_PORT", "8443")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

logger = logging.getLogger(__name__)

_chromium_maintenance_task: asyncio.Task | None = None


async def cleanup_old_downloads(
    context: ContextTypes.DEFAULT_TYPE,
):
    now = time.time()

    directories = [
        "downloads",
        "ig_downloads",
    ]

    for directory in directories:
        if not os.path.exists(directory):
            continue

        for f in os.listdir(directory):
            file_path = os.path.join(
                directory,
                f,
            )

            if not os.path.isfile(file_path):
                continue

            try:
                if os.stat(file_path).st_mtime < now - 7200:
                    os.remove(file_path)

                    logger.info(f"🗑️ deleted: {file_path}")

            except Exception:
                logger.exception("cleanup failed")


async def on_startup(app):
    global _chromium_maintenance_task

    await init_http_session()

    await init_db()

    _chromium_maintenance_task = asyncio.create_task(chromium_maintenance_loop())

    from core.database.youtube import (
        drop_legacy_user_youtube_archive_table,
        purge_incomplete_youtube_cache,
    )

    await drop_legacy_user_youtube_archive_table()
    removed = await purge_incomplete_youtube_cache()
    if removed > 0:
        logger.info("YT cache: removed %s incomplete/ناشناس rows", removed)

    logger.info("✅ HTTP Session initialized")
    logger.info("✅ Database initialized")
    logger.info("✅ Chromium periodic maintenance started")


async def on_shutdown(app):
    global _chromium_maintenance_task

    if _chromium_maintenance_task is not None and not _chromium_maintenance_task.done():
        _chromium_maintenance_task.cancel()
        try:
            await _chromium_maintenance_task
        except asyncio.CancelledError:
            pass

    try:
        await close_http_session()
        logger.info("✅ HTTP session closed on shutdown")
    except Exception:
        logger.exception("HTTP session cleanup on shutdown failed")

    try:
        await get_browser_manager().cleanup()
        logger.info("✅ Playwright browser cleaned up on shutdown")
    except Exception:
        logger.exception("Playwright cleanup on shutdown failed")


def main():
    if not BOT_TOKEN:
        raise RuntimeError(
            "TELEGRAM_BOT_TOKEN (or BOT_TOKEN) is not set in the environment."
        )

    application = (
        ApplicationBuilder()
        .token(BOT_TOKEN)
        .concurrent_updates(True)
        .post_init(on_startup)
        .post_shutdown(on_shutdown)
        .build()
    )

    if application.job_queue:
        application.job_queue.run_repeating(
            cleanup_old_downloads,
            interval=7200,
            first=30,
        )
        application.job_queue.run_repeating(
            send_hourly_monitoring_report,
            interval=3600,
            first=seconds_until_next_hour_tehran(),
            name="hourly_monitoring_report",
        )
        logger.info("✅ Hourly monitoring report scheduled")

    register_all_handlers(application)

    logger.info("✅ Telegram bot started")

    port = int(LISTEN_PORT)
    webhook_url = WEBHOOK_BASE_URL
    if webhook_url and not webhook_url.rstrip("/").endswith(BOT_TOKEN):
        webhook_url = f"{webhook_url.rstrip('/')}/{BOT_TOKEN}"

    webhook_allowed_updates = [
        "message",
        "edited_message",
        "callback_query",
        "pre_checkout_query",
        "shipping_query",
    ]

    if webhook_url:
        application.run_webhook(
            listen="0.0.0.0",
            port=port,
            url_path=BOT_TOKEN,
            webhook_url=webhook_url,
            drop_pending_updates=True,
            allowed_updates=webhook_allowed_updates,
        )
    else:
        logger.info("WEBHOOK_URL not set — running in polling mode")
        application.run_polling(
            drop_pending_updates=True,
            allowed_updates=webhook_allowed_updates,
        )


if __name__ == "__main__":
    main()
