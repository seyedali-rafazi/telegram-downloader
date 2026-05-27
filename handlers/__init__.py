# handlers/__init__.py

import re
from telegram import Update
from telegram.ext import (
    MessageHandler,
    CommandHandler,
    filters,
    CallbackQueryHandler,
    PreCheckoutQueryHandler,
    ContextTypes,
)
from core.constants import *
from .commands import cmd_start
from .menus import (
    btn_yt_req,
    btn_ig_req,
    btn_ig_link_dl_req,
    btn_back_action,
    btn_yt_last5_req,
    btn_yt_ch_search_req,
    btn_yt_global_req,
    btn_yt_link_vid_req,
    btn_yt_link_mp3_req,
    btn_yt_top_videos_req,
    btn_yt_my_cache_req,
    btn_yt_cache_search_title_req,
    btn_yt_cache_search_channel_req,
    yt_archive_callback,
    btn_support_req,
    btn_profile_req,
    btn_music_menu,
    btn_music_track_req,
    btn_music_album_req,
    btn_music_artist_req,
    btn_music_playlist_req,
    btn_music_identify_req,
    btn_tiktok_req,
    btn_tt_link_req,
    btn_tt_search_req,
    btn_tt_trend_req,
)
from .states import process_state_input, process_photo_input, process_media_input
from core.admin import (
    cmd_stats,
    cmd_setvip,
    cmd_setexpire,
    cmd_userinfo,
    cmd_messageuser,
    cmd_reset_limits,
    cmd_toggle_yt,
    cmd_resetuser,
    cmd_addvip_all,
    cmd_addcloud,
    cmd_give_5gb_vips,
    cmd_fix_yt_cache,
    cmd_clean_yt_cache,
    cmd_channel_blacklist,
    cmd_blockword,
    cmd_monitor_report,
)
from .states.state_music import handle_music_callback
from .states.state_insta import handle_insta_callback
from .payment import (
    btn_buy_vip,
    precheckout_callback,
    successful_payment_callback,
    handle_tos_acceptance,
)
from handlers.states.youtube import (
    youtube_destination_callback,
    youtube_delivery_callback,
    youtube_quality_callback,
)

from .menus.cloud import btn_cloud_storage_menu
from handlers.states.state_cloud import (
    start_cloud_upload,
    handle_cloud_file_upload,
    cancel_cloud_upload,
    WAIT_FOR_FILE,
)
from .menus.cloud import (
    btn_buy_cloud_menu,
    btn_cloud_files,
    btn_buy_cloud_size,
)
from .payment import accept_cloud_purchase_tos


def register_all_handlers(application):

    # دستورات ادمین
    application.add_handler(CommandHandler("stats", cmd_stats))
    application.add_handler(CommandHandler("setvip", cmd_setvip))
    application.add_handler(CommandHandler("setexpire", cmd_setexpire))
    application.add_handler(CommandHandler("userinfo", cmd_userinfo))
    application.add_handler(CommandHandler("messageuser", cmd_messageuser))
    application.add_handler(CommandHandler("resetlimits", cmd_reset_limits))
    application.add_handler(CommandHandler("limit_yt", cmd_toggle_yt))
    application.add_handler(CommandHandler("resetuser", cmd_resetuser))
    application.add_handler(CommandHandler("addvipall", cmd_addvip_all))
    application.add_handler(CommandHandler("addcloud", cmd_addcloud))
    application.add_handler(CommandHandler("give5gbvips", cmd_give_5gb_vips))
    application.add_handler(CommandHandler("fixytcache", cmd_fix_yt_cache))
    application.add_handler(CommandHandler("cleanytcache", cmd_clean_yt_cache))
    application.add_handler(
        CommandHandler("channelblacklist", cmd_channel_blacklist)
    )
    application.add_handler(CommandHandler("blockword", cmd_blockword))
    application.add_handler(CommandHandler("monitor", cmd_monitor_report))

    application.add_handler(CommandHandler("start", cmd_start))

    application.add_handler(
        MessageHandler(filters.Regex(f"^{re.escape(BTN_BACK)}$"), btn_back_action)
    )

    application.add_handler(
        MessageHandler(filters.Regex(f"^{re.escape(BTN_DL_YOUTUBE)}$"), btn_yt_req)
    )
    application.add_handler(
        MessageHandler(
            filters.Regex(f"^{re.escape(BTN_YT_MY_CACHE)}$"), btn_yt_my_cache_req
        )
    )

    application.add_handler(
        MessageHandler(filters.Regex(f"^{re.escape(BTN_YT_LAST5)}$"), btn_yt_last5_req)
    )
    application.add_handler(
        MessageHandler(
            filters.Regex(f"^{re.escape(BTN_YT_CH_SEARCH)}$"), btn_yt_ch_search_req
        )
    )
    application.add_handler(
        MessageHandler(
            filters.Regex(f"^{re.escape(BTN_YT_GLOBAL)}$"), btn_yt_global_req
        )
    )
    application.add_handler(
        MessageHandler(
            filters.Regex(f"^{re.escape(BTN_YT_LINK_VID)}$"), btn_yt_link_vid_req
        )
    )
    application.add_handler(
        MessageHandler(
            filters.Regex(f"^{re.escape(BTN_YT_LINK_MP3)}$"), btn_yt_link_mp3_req
        )
    )
    application.add_handler(
        CallbackQueryHandler(youtube_destination_callback, pattern="^ytdest_")
    )
    application.add_handler(
        CallbackQueryHandler(youtube_delivery_callback, pattern="^ytdel_")
    )
    application.add_handler(
        CallbackQueryHandler(youtube_quality_callback, pattern="^ytqual_")
    )
    application.add_handler(
        MessageHandler(
            filters.Regex(f"^{re.escape(BTN_YT_TOP_VIDEOS)}$"), btn_yt_top_videos_req
        )
    )
    application.add_handler(
        MessageHandler(
            filters.Regex(f"^{re.escape(BTN_YT_CACHE_SEARCH_CHANNEL)}$"),
            btn_yt_cache_search_channel_req,
        )
    )
    application.add_handler(
        MessageHandler(
            filters.Regex(f"^{re.escape(BTN_YT_CACHE_SEARCH_TITLE)}$"),
            btn_yt_cache_search_title_req,
        )
    )
    application.add_handler(
        CallbackQueryHandler(yt_archive_callback, pattern=r"^ytarc_")
    )

    application.add_handler(
        MessageHandler(filters.Regex(f"^{re.escape(BTN_DL_INSTA)}$"), btn_ig_req)
    )
    application.add_handler(
        MessageHandler(
            filters.Regex(f"^{re.escape(BTN_IG_LINK_DL)}$"), btn_ig_link_dl_req
        )
    )

    application.add_handler(
        MessageHandler(filters.Regex(f"^{re.escape(BTN_MUSIC)}$"), btn_music_menu)
    )
    application.add_handler(
        MessageHandler(
            filters.Regex(f"^{re.escape(BTN_MUSIC_TRACK)}$"), btn_music_track_req
        )
    )
    application.add_handler(
        MessageHandler(
            filters.Regex(f"^{re.escape(BTN_MUSIC_ALBUM)}$"), btn_music_album_req
        )
    )
    application.add_handler(
        MessageHandler(
            filters.Regex(f"^{re.escape(BTN_MUSIC_ARTIST)}$"), btn_music_artist_req
        )
    )
    application.add_handler(
        MessageHandler(
            filters.Regex(f"^{re.escape(BTN_MUSIC_PLAYLIST)}$"), btn_music_playlist_req
        )
    )
    application.add_handler(
        MessageHandler(
            filters.Regex(f"^{re.escape(BTN_MUSIC_IDENTIFY)}$"), btn_music_identify_req
        )
    )
    application.add_handler(
        CallbackQueryHandler(
            handle_music_callback,
            pattern=r"^(album_|playlist_|artist_|toptracks_|dltrack_)",
        )
    )
    application.add_handler(
        CallbackQueryHandler(
            handle_insta_callback,
            pattern=r"^ig_dl_",
        )
    )

    application.add_handler(
        MessageHandler(filters.Regex(f"^{re.escape(BTN_BUY_VIP)}$"), btn_buy_vip)
    )
    application.add_handler(
        CallbackQueryHandler(handle_tos_acceptance, pattern="^accept_tos$")
    )
    application.add_handler(PreCheckoutQueryHandler(precheckout_callback))
    application.add_handler(
        MessageHandler(filters.SUCCESSFUL_PAYMENT, successful_payment_callback)
    )

    application.add_handler(
        MessageHandler(filters.Regex(f"^{re.escape(BTN_DL_TIKTOK)}$"), btn_tiktok_req)
    )
    application.add_handler(
        MessageHandler(filters.Regex(f"^{re.escape(BTN_TT_LINK)}$"), btn_tt_link_req)
    )
    application.add_handler(
        MessageHandler(
            filters.Regex(f"^{re.escape(BTN_TT_SEARCH)}$"), btn_tt_search_req
        )
    )
    application.add_handler(
        MessageHandler(filters.Regex(f"^{re.escape(BTN_TT_TREND)}$"), btn_tt_trend_req
    )

    application.add_handler(
        MessageHandler(filters.Regex(f"^{re.escape(BTN_SUPPORT)}$"), btn_support_req)
    )

    application.add_handler(MessageHandler(filters.Text(BTN_PROFILE), btn_profile_req))

    application.add_handler(
        MessageHandler(
            filters.Regex(f"^{re.escape(BTN_CLOUD_STORAGE)}$"), btn_cloud_storage_menu
        )
    )

    from telegram.ext import ConversationHandler

    cloud_conv = ConversationHandler(
        entry_points=[
            MessageHandler(
                filters.Regex(f"^{re.escape(BTN_UPLOAD_TO_CLOUD)}$"), start_cloud_upload
            )
        ],
        states={
            WAIT_FOR_FILE: [
                MessageHandler(
                    filters.Document.ALL
                    | filters.VIDEO
                    | filters.AUDIO
                    | filters.PHOTO,
                    handle_cloud_file_upload,
                ),
            ],
        },
        fallbacks=[CommandHandler("cancel", cancel_cloud_upload)],
    )
    application.add_handler(cloud_conv)

    application.add_handler(
        CallbackQueryHandler(btn_cloud_storage_menu, pattern="^cloud_storage$")
    )
    application.add_handler(
        CallbackQueryHandler(btn_buy_cloud_menu, pattern="^cloud_buy_menu$")
    )
    application.add_handler(
        CallbackQueryHandler(btn_cloud_files, pattern="^cloud_files$")
    )

    async def handle_cloud_back(update: Update, context: ContextTypes.DEFAULT_TYPE):
        await btn_cloud_storage_menu(update, context)

    application.add_handler(
        CallbackQueryHandler(handle_cloud_back, pattern="^cloud_back$")
    )

    async def handle_cloud_buy_5gb(update: Update, context: ContextTypes.DEFAULT_TYPE):
        await btn_buy_cloud_size(update, context, 5)

    async def handle_cloud_buy_10gb(update: Update, context: ContextTypes.DEFAULT_TYPE):
        await btn_buy_cloud_size(update, context, 10)

    async def handle_cloud_buy_20gb(update: Update, context: ContextTypes.DEFAULT_TYPE):
        await btn_buy_cloud_size(update, context, 20)

    async def handle_cloud_buy_50gb(update: Update, context: ContextTypes.DEFAULT_TYPE):
        await btn_buy_cloud_size(update, context, 50)

    application.add_handler(
        CallbackQueryHandler(handle_cloud_buy_5gb, pattern="^cloud_buy_5gb$")
    )
    application.add_handler(
        CallbackQueryHandler(handle_cloud_buy_10gb, pattern="^cloud_buy_10gb$")
    )
    application.add_handler(
        CallbackQueryHandler(handle_cloud_buy_20gb, pattern="^cloud_buy_20gb$")
    )
    application.add_handler(
        CallbackQueryHandler(handle_cloud_buy_50gb, pattern="^cloud_buy_50gb$")
    )

    async def handle_cloud_purchase_tos(
        update: Update, context: ContextTypes.DEFAULT_TYPE
    ):
        query = update.callback_query
        match = re.search(r"accept_cloud_purchase_(\d+)", query.data)
        if match:
            size_gb = int(match.group(1))
            await accept_cloud_purchase_tos(update, context, size_gb)

    application.add_handler(
        CallbackQueryHandler(
            handle_cloud_purchase_tos, pattern=r"^accept_cloud_purchase_\d+$"
        )
    )

    async def handle_back_main_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
        await cmd_start(update, context)

    application.add_handler(
        CallbackQueryHandler(handle_back_main_menu, pattern="^back_main_menu$")
    )

    async def handle_cloud_upload_callback(
        update: Update, context: ContextTypes.DEFAULT_TYPE
    ):
        await start_cloud_upload(update, context)

    application.add_handler(
        CallbackQueryHandler(handle_cloud_upload_callback, pattern="^cloud_upload$")
    )

    application.add_handler(
        MessageHandler(
            filters.ChatType.PRIVATE
            & (filters.VOICE | filters.AUDIO | filters.VIDEO | filters.VIDEO_NOTE),
            process_media_input,
        )
    )

    application.add_handler(
        MessageHandler(
            filters.ChatType.PRIVATE & filters.TEXT & ~filters.COMMAND,
            process_state_input,
        )
    )

    application.add_handler(
        MessageHandler(
            filters.ChatType.PRIVATE & (filters.PHOTO | filters.Document.IMAGE),
            process_photo_input,
        )
    )
