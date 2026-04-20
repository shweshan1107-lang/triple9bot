import os
from dotenv import load_dotenv
from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    ReplyKeyboardMarkup,
    InputMediaPhoto,
)
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

SITE_NAME = "Triple9"

GAME_LINK = "https://heylink.me/triplenine7/"
TELEGRAM_LINK = "https://t.me/Triplenine_bot"
VIBER_LINK = "https://heylink.me/triplenine7/"
FACEBOOK_LINK = "https://www.facebook.com/share/1XGbucrDwo/?mibextid=wwXIfr"

WELCOME_VIDEO = "welcome1.mp4"
CONTACT_VIDEO = "contact3.mp4"

BONUS_TEXT = """⏰ Bonus Time ⏰

━━━━━━━━━━━━
🎉 ကြိုက်နှစ်သက်ရာ game အားရွေးချယ်ဆော့ကစားနိုင်ပါသည်။ 🎉
━━━━━━━━━━━━
"""

CONTACT_TEXT = f"""⏰ 24 နာရီအချိန်မရွေးဝန်ဆောင်မှုပေးပါတယ်။
အသေးစိတ် သိရှိလိုပါက 📞 Viber / 📞 Telegram တို့ကနေ
ဆက်သွယ်မေးမြန်းနိုင်ပါတယ်။

💌 {SITE_NAME}
✅ အလျော်အစားမှန်ကန်ပြီး ဆာဗာထိန်းချုပ်မှုလုံးဝမရှိ
✅ ငွေကြေးအာမခံချက် 100% အပြည့်

👇 အက်မင်များထံဆက်သွယ်ရန် အောက်ကခလုတ်ကိုနှိပ်လိုက်ပါ။
"""

PROVIDER_CARDS = {
    "jili": [
        {"image": "jili-01.jpg", "caption": "JILI ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 1/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "jili-02.jpg", "caption": "JILI ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 2/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "jili-03.jpg", "caption": "JILI ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 3/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "jili-04.jpg", "caption": "JILI ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 4/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "jili-05.jpg", "caption": "JILI ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 5/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
    ],

    "pg": [
        {"image": "pg-01.jpg", "caption": "PG Soft ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 1/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "pg-02.jpg", "caption": "PG Soft ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 2/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "pg-03.jpg", "caption": "PG Soft ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 3/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "pg-04.jpg", "caption": "PG Soft ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 4/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "pg-05.jpg", "caption": "PG Soft ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 5/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
    ],

    "cewin": [
        {"image": "aw-01.jpg", "caption": "CEWIN ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 1/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "aw-02.jpg", "caption": "CEWIN ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 2/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "aw-03.jpg", "caption": "CEWIN ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 3/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "aw-04.jpg", "caption": "CEWIN ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 4/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "aw-05.jpg", "caption": "CEWIN ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 5/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
    ],

    "jdb": [
        {"image": "jdb-01.jpg", "caption": "JDB ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 1/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "jdb-02.jpg", "caption": "JDB ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 2/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "jdb-03.jpg", "caption": "JDB ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 3/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "jdb-04.jpg", "caption": "JDB ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 4/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "jdb-05.jpg", "caption": "JDB ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 5/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
    ],

    "worldmatch": [
        {"image": "wm-01.jpg", "caption": "WM ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 1/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "wm-02.jpg", "caption": "WM ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 2/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "wm-03.jpg", "caption": "WM ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 3/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "wm-04.jpg", "caption": "WM ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 4/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "wm-05.jpg", "caption": "WM ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 5/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
    ],

    "yb": [
        {"image": "yb-01.jpg", "caption": "YB ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 1/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "yb-02.jpg", "caption": "YB ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 2/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "yb-03.jpg", "caption": "YB ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 3/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "yb-04.jpg", "caption": "YB ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 4/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "yb-05.jpg", "caption": "YB ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 5/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
    ],

    "pp": [
        {"image": "pp-01.jpg", "caption": "PP ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 1/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "pp-02.jpg", "caption": "PP ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 2/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "pp-03.jpg", "caption": "PP ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 3/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "pp-04.jpg", "caption": "PP ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 4/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "pp-05.jpg", "caption": "PP ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 5/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
    ],

    "bng": [
        {"image": "bng-01.jpg", "caption": "BNG ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 1/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "bng-02.jpg", "caption": "BNG ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 2/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "bng-03.jpg", "caption": "BNG ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 3/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "bng-04.jpg", "caption": "BNG ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 4/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "bng-05.jpg", "caption": "BNG ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 5/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
    ],

    "live22": [
        {"image": "live-01.jpg", "caption": "Live 22 ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 1/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "live-02.jpg", "caption": "Live 22 ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 2/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "live-03.jpg", "caption": "Live 22 ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 3/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "live-04.jpg", "caption": "Live 22 ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 4/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "live-05.jpg", "caption": "Live 22 ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 5/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
    ],

    "kingmaker": [
        {"image": "KM-01.jpg", "caption": "KingMaker ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 1/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "KM-02.jpg", "caption": "KingMaker ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 2/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "KM-03.jpg", "caption": "KingMaker ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 3/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "KM-04.jpg", "caption": "KingMaker ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 4/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
        {"image": "KM-05.jpg", "caption": "KingMaker ငွေထုတ်အများဆုံး ဂိမ်း 5ခု — 5/5", "button_text": "💎 ယခုကစားမည်", "button_url": GAME_LINK},
    ],
}


def bottom_menu_keyboard():
    return ReplyKeyboardMarkup(
        [
            ["⏰ Bonus Time ⏰"],
            ["🏠 မူလသို့သွားမည်", "☎️ အက်မင်အားဆက်သွယ်မယ်"],
        ],
        resize_keyboard=True,
        is_persistent=True,
        one_time_keyboard=False,
        input_field_placeholder="Menu တစ်ခုရွေးပါ",
    )


def main_menu_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🔗 လော့အင့်", url=GAME_LINK)],
        [
            InlineKeyboardButton("💬 Telegram", url=TELEGRAM_LINK),
            InlineKeyboardButton("📱 Viber", url=VIBER_LINK),
        ],
        [InlineKeyboardButton("FACEBOOK", url=FACEBOOK_LINK)],
    ])


def contact_keyboard():
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton("💬 Telegram", url=TELEGRAM_LINK),
            InlineKeyboardButton("📱 Viber", url=VIBER_LINK),
        ],
        [InlineKeyboardButton("FACEBOOK", url=FACEBOOK_LINK)],
        [InlineKeyboardButton("🏠 Home", callback_data="go_home")],
    ])


def bonus_menu_keyboard(page=1):
    if page == 1:
        return InlineKeyboardMarkup([
            [InlineKeyboardButton("⏰ Bonus Time ⏰", callback_data="bonus_title")],
            [
                InlineKeyboardButton("PG Soft", callback_data="provider_pg"),
                InlineKeyboardButton("CEWIN", callback_data="provider_cewin"),
            ],
            [
                InlineKeyboardButton("JILI", callback_data="provider_jili"),
                InlineKeyboardButton("PP", callback_data="provider_pp"),
            ],
            [InlineKeyboardButton("JDB", callback_data="provider_jdb")],
            [
                InlineKeyboardButton("◀", callback_data="bonus_prev"),
                InlineKeyboardButton("1/2", callback_data="bonus_page"),
                InlineKeyboardButton("▶", callback_data="bonus_next"),
            ],
            [InlineKeyboardButton("🏠 Home", callback_data="go_home")],
        ])
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("⏰ Bonus Time ⏰", callback_data="bonus_title")],
        [
            InlineKeyboardButton("WM", callback_data="provider_worldmatch"),
            InlineKeyboardButton("YB", callback_data="provider_yb"),
        ],
        [
            InlineKeyboardButton("Live 22", callback_data="provider_live22"),
            InlineKeyboardButton("BNG", callback_data="provider_bng"),
        ],
        [InlineKeyboardButton("KingMaker", callback_data="provider_kingmaker")],
        [
            InlineKeyboardButton("◀", callback_data="bonus_prev"),
            InlineKeyboardButton("2/2", callback_data="bonus_page"),
            InlineKeyboardButton("▶", callback_data="bonus_next"),
        ],
        [InlineKeyboardButton("🏠 Home", callback_data="go_home")],
    ])


def provider_card_keyboard(provider_key, index, total, button_text, button_url):
    return InlineKeyboardMarkup([
        [InlineKeyboardButton(button_text, url=button_url)],
        [
            InlineKeyboardButton("◀", callback_data=f"card_prev:{provider_key}:{index}"),
            InlineKeyboardButton(f"{index+1}/{total}", callback_data="card_page"),
            InlineKeyboardButton("▶", callback_data=f"card_next:{provider_key}:{index}"),
        ],
        [InlineKeyboardButton("🔙 Provider List", callback_data="bonus_menu")],
        [InlineKeyboardButton("🏠 Home", callback_data="go_home")],
    ])


def welcome_caption(first_name: str) -> str:
    return f"""👋 မင်္ဂလာပါ {first_name}!

ရွှေမြန်မာတို့အတွက်
မြန်မာ-ထိုင်း-မလေးရှား-ကိုရီးယား-ဂျပန် တွင်လိုင်စင် အာမခံချက်ရှိသော
ယုံကြည်စိတ်ချရသည့် ဝန်ဆောင်မှုဖြစ်ပါတယ် ✨✨✨
"""


async def send_home_menu(message, first_name):
    caption = welcome_caption(first_name)

    print("WELCOME_VIDEO =", WELCOME_VIDEO)
    print("exists =", os.path.exists(WELCOME_VIDEO))

    if os.path.exists(WELCOME_VIDEO):
        try:
            with open(WELCOME_VIDEO, "rb") as video:
                await message.reply_video(
                    video=video,
                    caption=caption,
                    reply_markup=main_menu_keyboard(),
                    supports_streaming=True,
                    read_timeout=120,
                    write_timeout=120,
                    connect_timeout=60,
                    pool_timeout=60,
                )
        except Exception as e:
            print("welcome video error:", e)
            await message.reply_text(
                caption,
                reply_markup=main_menu_keyboard()
            )
    else:
        await message.reply_text(
            caption,
            reply_markup=main_menu_keyboard()
        )

    await message.reply_text(
        "အောက်က menu ကိုရွေးပါ။",
        reply_markup=bottom_menu_keyboard()
    )

async def send_contact_menu(message):
    sent_anything = False

    try:
        if os.path.exists(CONTACT_VIDEO):
            with open(CONTACT_VIDEO, "rb") as video:
                await message.reply_video(
                    video=video,
                    caption=CONTACT_TEXT,
                    reply_markup=contact_keyboard(),
                    supports_streaming=True,
                    read_timeout=120,
                    write_timeout=120,
                    connect_timeout=60,
                    pool_timeout=60,
                )
                sent_anything = True
    except Exception as e:
        print(f"send_contact_menu video error: {e}")

    if not sent_anything:
        await message.reply_text(
            CONTACT_TEXT,
            reply_markup=contact_keyboard()
        )


async def send_provider_card(chat_id, context, provider_key, index):
    cards = PROVIDER_CARDS[provider_key]
    card = cards[index]

    with open(card["image"], "rb") as photo:
        await context.bot.send_photo(
            chat_id=chat_id,
            photo=photo,
            caption=card["caption"],
            reply_markup=provider_card_keyboard(
                provider_key,
                index,
                len(cards),
                card["button_text"],
                card["button_url"],
            ),
            read_timeout=120,
            write_timeout=120,
            connect_timeout=60,
            pool_timeout=60,
        )


async def edit_provider_card(query, provider_key, index):
    cards = PROVIDER_CARDS[provider_key]
    card = cards[index]

    with open(card["image"], "rb") as photo:
        await query.edit_message_media(
            media=InputMediaPhoto(
                media=photo,
                caption=card["caption"]
            ),
            reply_markup=provider_card_keyboard(
                provider_key,
                index,
                len(cards),
                card["button_text"],
                card["button_url"],
            ),
        )


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    first_name = update.effective_user.first_name or "မိတ်ဆွေ"
    await send_home_menu(update.message, first_name)


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data in ("bonus_title", "bonus_page", "card_page"):
        return

    if query.data == "bonus_menu":
        try:
            await query.edit_message_caption(
                caption=BONUS_TEXT,
                reply_markup=bonus_menu_keyboard(1),
            )
        except Exception:
            await query.edit_message_text(
                text=BONUS_TEXT,
                reply_markup=bonus_menu_keyboard(1),
            )

    elif query.data == "bonus_next":
        try:
            await query.edit_message_caption(
                caption=BONUS_TEXT,
                reply_markup=bonus_menu_keyboard(2),
            )
        except Exception:
            await query.edit_message_text(
                text=BONUS_TEXT,
                reply_markup=bonus_menu_keyboard(2),
            )

    elif query.data == "bonus_prev":
        try:
            await query.edit_message_caption(
                caption=BONUS_TEXT,
                reply_markup=bonus_menu_keyboard(1),
            )
        except Exception:
            await query.edit_message_text(
                text=BONUS_TEXT,
                reply_markup=bonus_menu_keyboard(1),
            )

    elif query.data == "go_home":
        first_name = query.from_user.first_name or "မိတ်ဆွေ"
        await context.bot.send_message(
            chat_id=query.message.chat_id,
            text="🏠 Main Menu",
            reply_markup=bottom_menu_keyboard()
        )
        await send_home_menu(query.message, first_name)

    elif query.data.startswith("provider_"):
        provider_key = query.data.replace("provider_", "")
        if provider_key in PROVIDER_CARDS:
            await send_provider_card(query.message.chat_id, context, provider_key, 0)
        else:
            await query.answer(f"{provider_key.upper()} ကို နောက်မှထည့်မယ်", show_alert=False)

    elif query.data.startswith("card_next:"):
        _, provider_key, index = query.data.split(":")
        index = int(index)
        cards = PROVIDER_CARDS[provider_key]
        new_index = index + 1
        if new_index >= len(cards):
            new_index = 0
        await edit_provider_card(query, provider_key, new_index)

    elif query.data.startswith("card_prev:"):
        _, provider_key, index = query.data.split(":")
        index = int(index)
        cards = PROVIDER_CARDS[provider_key]
        new_index = index - 1
        if new_index < 0:
            new_index = len(cards) - 1
        await edit_provider_card(query, provider_key, new_index)


async def text_menu_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (update.message.text or "").strip()

    if text == "⏰ Bonus Time ⏰":
        await update.message.reply_text(
            BONUS_TEXT,
            reply_markup=bonus_menu_keyboard(1)
        )

    elif text == "🏠 မူလသို့သွားမည်":
        first_name = update.effective_user.first_name or "မိတ်ဆွေ"
        await send_home_menu(update.message, first_name)

    elif text == "☎️ အက်မင်အားဆက်သွယ်မယ်":
        await send_contact_menu(update.message)

    else:
        await update.message.reply_text(
            "အောက်က menu ကိုရွေးပါ။",
            reply_markup=bottom_menu_keyboard()
        )


def main():
    if not BOT_TOKEN:
        print("BOT_TOKEN not found in .env")
        return

    app = (
        Application.builder()
        .token(BOT_TOKEN)
        .connect_timeout(60)
        .read_timeout(120)
        .write_timeout(120)
        .pool_timeout(60)
        .build()
    )

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, text_menu_handler))

    print("Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()