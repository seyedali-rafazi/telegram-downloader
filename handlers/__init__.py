# handlers/__init__.py

import re
from telegram import Update
from telegram.ext import (
    MessageHandler,
    CommandHandler,
    filters,
    CallbackQueryHandler,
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
    cmd_fix_yt_cache,
    cmd_clean_yt_cache,
    cmd_channel_blacklist,
    cmd_blockword,
    cmd_monitor_report,
)
from .states.state_music import handle_music_callback
from .states.state_insta import handle_insta_callback
from handlers.states.youtube import (
    youtube_delivery_callback,
    youtube_quality_callback,
)


def register_all_handlers(application):

    application.add_handler(CommandHandler("stats", cmd_stats))
    application.add_handler(CommandHandler("setvip", cmd_setvip))
    application.add_handler(CommandHandler("setexpire", cmd_setexpire))
    application.add_handler(CommandHandler("userinfo", cmd_userinfo))
    application.add_handler(CommandHandler("messageuser", cmd_messageuser))
    application.add_handler(CommandHandler("resetlimits", cmd_reset_limits))
    application.add_handler(CommandHandler("limit_yt", cmd_toggle_yt))
    application.add_handler(CommandHandler("resetuser", cmd_resetuser))
    application.add_handler(CommandHandler("addvipall", cmd_addvip_all))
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
        MessageHandler(filters.Regex(f"^{re.escape(BTN_TT_TREND)}$"), btn_tt_trend_req)
    )

    application.add_handler(
        MessageHandler(filters.Regex(f"^{re.escape(BTN_SUPPORT)}$"), btn_support_req)
    )

    application.add_handler(MessageHandler(filters.Text(BTN_PROFILE), btn_profile_req))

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
