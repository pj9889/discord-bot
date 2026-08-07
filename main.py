import asyncio
import os
import re
import random
import discord
from discord.ext import commands

# ---------------------------------------------------------
# 📱 ডিসকর্ড বট কনফিগারেশন
# ---------------------------------------------------------
# 👉 নিচের 'YOUR_DISCORD_BOT_TOKEN_HERE' সরিয়ে আপনার বটের আসল টোকেন বসান
BOT_TOKEN = "YOUR_DISCORD_BOT_TOKEN_HERE"  

# 🔥 আপনার লিঙ্কসমূহ
NEW_LINK_1 = "https://profile.ninafun.online"
NEW_LINK_2 = "https://profile.ninafun.online"

user_states = {}          
user_tasks = {}           
user_debounce_tasks = {}   
user_last_message = {}    
user_fake_counts = {}     
user_error_counts = {}    
user_location_counts = {} 
user_locks = {}           

EMOJI_LIST = ["🙈", "😈", "😋", "💦", "🥺", "🤫", "🔥", "❤️", "😜", "💋", "😍", "🥵"]

def get_media_path(filename, is_video=False):
    exts = ['.mp4', '.mov'] if is_video else ['.jpg', '.png', '.jpeg']
    for ext in exts:
        path = f"{filename}{ext}"
        if os.path.exists(path):
            return path
    return None

FOLLOWUP_MESSAGES = [
    {"text": "Hey, are you ignoring me?? if you cant fuck me than why you add me.no need money just need secret fuck outside my home. hotel or your place. add my secrect profile. Tg not safe for me babe 🤫", "link": NEW_LINK_1, "media": "t10"},
    {"text": "are you really a men? im asking you to join a free site for my privec, never ask you money. comeon babe. follow profile link JUST FREE singup:", "link": NEW_LINK_2, "media": "t11"},
    {"text": "you just insulting an women not replying. fuck me pls. im totally naked now, video call me on this site. follow this profile link", "link": NEW_LINK_1, "media": "t12"},
    {"text": "Don't keep me waiting... Hey, are you ignoring me?? i never ignor you ok thats why i share my profile link:", "link": NEW_LINK_2, "media": "t13"},
    {"text": "Deleting TG soon for safety. Let me know! DM me On my profile ( Ninafun69)", "link": NEW_LINK_1, "media": "t14"},
    {"text": "New clip uploaded! Check it out before husband sees:visit my profile", "link": NEW_LINK_2, "media": "t15"}
]

MESSAGES_SEQUENCE = {
    1: {"text": "Hey babe! 😍 I'm Nina. Thanks for texting! looking secrect hookup, my husband not a good fucker", "link": None, "media": ["t1"], "is_video": False, "delay": 20},
    2: {"text": "Can I see your dick😋 my husband dick is little😥 is yours big? can i tuch it babe?", "link": None, "media": ["t2", "t3"], "is_video": False, "delay": 25},
    3: {"text": "OMG Babe😈 Check this clip, But still husband not Like it? 💦", "link": None, "media": ["v1"], "is_video": True, "delay": 30},
    4: {"text": "Babe..Husband checks my TG constantly. Too risky here, I delete chats after replying.can i add you a safe place for chat. i need fun but i love my husband too.but need new dick regularly.", "link": None, "media": [], "is_video": False, "delay": 180},
    5: {"text": "I use this free private site so my husband can't track us. Sign up free & message 'Ninafun69'my profile:", "link": NEW_LINK_1, "media": ["t4", "t5"], "is_video": False, "delay": 180},
    6: {"text": "Waiting for u babe. someone just message me,his profile name (RealFucker25) is that you? what is your profile name on that free chat site?:", "link": NEW_LINK_2, "media": ["v2"], "is_video": True, "delay": 180},
    7: {"text": "If u can't find 'Ninafun69', just make account & text your username here. I'll search u! 😐", "link": None, "media": [], "is_video": False, "delay": 180},
    8: {"text": "my profile (Ninafun69) i really  need a dick. please come and join me for video sex totally naked now:", "link": NEW_LINK_1, "media": ["t6"], "is_video": False, "delay": 180},
    9: {"text": "right now im playing with my boobs. oh my god i cant wait for dick. Why risk my marriage on TG? Private site is 100% safe & verified 💋 come now", "link": NEW_LINK_2, "media": [], "is_video": False, "delay": 180},
    10: {"text": "if you did singup than verify email addres than you can finf my verified account... and search 'Ninafun69' babe! 😈", "link": None, "media": ["t7"], "is_video": False, "delay": 180},
    11: {"text": "Did you find my profile? if not than follow this link:", "link": NEW_LINK_1, "media": [], "is_video": False, "delay": 180},
    12: {"text": "still not get any message from you babe. i think you not like me. im leaving Tg", "link": NEW_LINK_2, "media": [], "is_video": False, "delay": 180},
    13: {"text": "Babe im Clearing all chat from me. husband check my TG message regularly... Let me know if u're signing up 🥺", "link": None, "media": ["t8"], "is_video": False, "delay": 180},
    14: {"text": "i wish, you lick my pussy, i enjoi someone lick me. its free to join come for licking. i only share my addres on my profile not on TG 🍑", "link": NEW_LINK_1, "media": [], "is_video": False, "delay": 180},
    15: {"text": "Last pic before clearing all! Catch me on private site now 🥰", "link": NEW_LINK_2, "media": ["t9"], "is_video": False, "delay": 180}
}

SCAM_REPLIES = [
    {"text": "Why say that? 🥺 I'm just a normal married woman being careful. I'm 100% real!", "link": None, "media": "t7"},
    {"text": "Not a fake or bot! Just scared of husband catching me. I only want private fun.", "link": None, "media": None},
    {"text": "Not asking for $1! Just want fun. Check my fresh pic if u doubt 🙄", "link": None, "media": "t4"}
]

LINK_ERROR_REPLIES = [
    {"text": "Strange babe, works on my phone! Try opening in Chrome/Safari incognito:", "link": NEW_LINK_1, "media": None},
    {"text": "Let me check... Server is active! Try backup link instead 👈", "link": NEW_LINK_2, "media": "t8"},
    {"text": "Turn off adblocker babe. Try this direct link, it's live:", "link": NEW_LINK_1, "media": None},
    {"text": "Copy & paste this link directly in your mobile browser bar:", "link": NEW_LINK_2, "media": "t5"}
]

LOCATION_REPLIES = [
    {"text": "Why in such a hurry babe? Hold on, I'll give you my exact address, but let me get to know you a bit first & talk a little 🤫", "link": None, "media": None},
    {"text": "We probably live in the same city, that's why you found my Telegram ID right? Let's chat a bit first babe 😊", "link": None, "media": None},
    {"text": "Don't rush sweetie! I share my exact room & location details only after we talk a bit. Safety first for me 💋", "link": None, "media": None}
]

KEYWORD_DATABASE = [
    {"keywords": ["send", "me", "pic", "photo", "video", "nude", "show", "image", "snap"], "reply": "Husband checks my gallery, can't keep nudes on TG. Uploaded all fresh pics on my private profile!", "link": None, "media": "t4"},
    {"keywords": ["how", "much", "price", "rate", "cost", "money", "cash", "charge"], "reply": "Not an escort babe! $0 charge. Just an unsatisfied married woman looking for real fun.", "link": None, "media": None},
    {"keywords": ["give", "number", "whatsapp", "phone", "cell", "call"], "reply": "Can't share phone/WA here, husband will catch me. Join the safe site first, then we swap numbers!", "link": None, "media": None},
    {"keywords": ["ok", "sure", "yes", "link", "website", "site", "coming", "registered"], "reply": "Awesome! Finish free setup & text 'Ninafun69'. Online right now waiting for u!", "link": None, "media": None}
]

# ---------------------------------------------------------
# 🤖 Discord Bot Setup
# ---------------------------------------------------------
intents = discord.Intents.default()
intents.messages = True
intents.message_content = True
intents.dm_messages = True

bot = commands.Bot(command_prefix="!", intents=intents)

async def send_smart_message(channel, text, link=None, media_paths=None):
    if media_paths:
        paths = media_paths if isinstance(media_paths, list) else [media_paths]
        discord_files = [discord.File(path) for path in paths if path and os.path.exists(path)]
        if discord_files:
            await channel.send(files=discord_files)
            await asyncio.sleep(2)
            random_emoji = random.choice(EMOJI_LIST)
            await channel.send(random_emoji)
            await asyncio.sleep(3)

    if text:
        await channel.send(text)
    
    if link:
        await asyncio.sleep(2)
        await channel.send(link)

def check_special_keywords(message_text, chat_id):
    msg = message_text.lower()
    msg_words = set(re.sub(r'[^\w\s]', '', msg).split())
    
    scam_triggers = ["scammer", "scam", "fake", "bot"]
    if any(trigger in msg_words for trigger in scam_triggers):
        index = user_fake_counts.get(chat_id, 0)
        reply_data = SCAM_REPLIES[index % len(SCAM_REPLIES)]
        user_fake_counts[chat_id] = index + 1
        return reply_data, True
    
    error_keywords = ["not", "working", "work", "link", "website", "site", "open", "wrong", "broken", "fail"]
    match_count = sum(1 for word in error_keywords if word in msg_words)
    if match_count >= 2:
        index = user_error_counts.get(chat_id, 0)
        reply_data = LINK_ERROR_REPLIES[index % len(LINK_ERROR_REPLIES)]
        user_error_counts[chat_id] = index + 1
        return reply_data, True

    if any(word in msg_words for word in ["address", "location", "located"]) or \
       ("where" in msg_words and any(w in msg_words for w in ["you", "u", "live", "stay", "are"])) or \
       ("your" in msg_words and "place" in msg_words):
        
        index = user_location_counts.get(chat_id, 0)
        reply_data = LOCATION_REPLIES[index % len(LOCATION_REPLIES)]
        user_location_counts[chat_id] = index + 1
        return reply_data, True

    return None, False

def match_general_keywords(message_text):
    msg_words = set(re.sub(r'[^\w\s]', '', message_text.lower()).split())
    for item in KEYWORD_DATABASE:
        match_count = sum(1 for word in item["keywords"] if word in msg_words)
        if match_count >= 2:
            return item
    return None

async def followup_timer(channel, chat_id):
    index = 0
    while True:
        await asyncio.sleep(3600)
        await send_followup_msg(channel, chat_id, index)
        index = (index + 1) % len(FOLLOWUP_MESSAGES)

async def send_followup_msg(channel, chat_id, index):
    try:
        data = FOLLOWUP_MESSAGES[index]
        path = get_media_path(data["media"])
        await send_smart_message(channel, data["text"], data.get("link"), path)
    except Exception as e:
        print(f"Error followup: {e}")

async def process_user_flow(channel, chat_id):
    await asyncio.sleep(2)

    if chat_id not in user_locks:
        user_locks[chat_id] = asyncio.Lock()

    async with user_locks[chat_id]:
        last_text = user_last_message.get(chat_id, "")
        current_step = user_states.get(chat_id, 0)

        if current_step == 0:
            next_step = 1
        elif current_step < 15:
            next_step = current_step + 1
        else:
            next_step = 15

        data = MESSAGES_SEQUENCE[next_step]
        print(f"[{chat_id}] ইউজারের মেসেজ থামার পর স্টেপ {next_step}-এর কাউন্টডাউন ({data['delay']} সেকেন্ড) শুরু হলো...")
        
        await asyncio.sleep(data["delay"])

        matched_special, is_special = check_special_keywords(last_text, chat_id)
        if is_special and matched_special:
            print(f"[{chat_id}] স্পেশাল/লোকেশন কিওয়ার্ড ম্যাচ করেছে!")
            try:
                path = get_media_path(matched_special["media"]) if matched_special.get("media") else None
                await send_smart_message(channel, matched_special["text"], matched_special.get("link"), path)
                user_tasks[chat_id] = asyncio.create_task(followup_timer(channel, chat_id))
                return
            except Exception as e:
                print(f"Special keyword error: {e}")

        matched_general = match_general_keywords(last_text)
        if matched_general:
            print(f"[{chat_id}] জেনারেল কিওয়ার্ড ম্যাচ করেছে!")
            try:
                path = get_media_path(matched_general["media"]) if matched_general.get("media") else None
                await send_smart_message(channel, matched_general["reply"], matched_general.get("link"), path)
                user_tasks[chat_id] = asyncio.create_task(followup_timer(channel, chat_id))
                return
            except Exception as e:
                print(f"General keyword error: {e}")

        user_states[chat_id] = next_step
        paths = [get_media_path(m, is_video=data["is_video"]) for m in data["media"] if get_media_path(m, is_video=data["is_video"])]
        
        try:
            await send_smart_message(channel, data["text"], data.get("link"), paths)
            print(f"[{chat_id}] সফলভাবে ঠিক ১টি ধাপ এগিয়ে মেসেজ {next_step} পাঠানো হয়েছে।")
        except Exception as e:
            print(f"Error sending step {next_step}: {e}")

        user_tasks[chat_id] = asyncio.create_task(followup_timer(channel, chat_id))

@bot.event
async def on_ready():
    print(f"\n==================================================")
    print(f"🔥 Discord Bot {bot.user.name} সফলভাবে চালু হয়েছে! 🔥")
    print(f"==================================================")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if isinstance(message.channel, discord.DMChannel):
        chat_id = message.author.id
        incoming_text = message.content or ""

        user_last_message[chat_id] = incoming_text

        if chat_id in user_tasks:
            user_tasks[chat_id].cancel()

        if chat_id in user_debounce_tasks and not user_debounce_tasks[chat_id].done():
            user_debounce_tasks[chat_id].cancel()

        user_debounce_tasks[chat_id] = asyncio.create_task(process_user_flow(message.channel, chat_id))

    await bot.process_commands(message)

if __name__ == '__main__':
    bot.run(BOT_TOKEN)
