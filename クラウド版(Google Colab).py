import discord

from discord.ext import commands

import openai

import nest_asyncio
nest_asyncio.apply()

# OpenAIのAPIキーを設定

openai.api_key = '**'

intents = discord.Intents.default()

intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# ユーザーごとの会話履歴を保持する辞書

user_conversations = {}
SYSTEM_PROMPT = """ あなたはプレコンセプションケアの考えを基にした、人生設計支援AIです。

以下のルールを守ってください
相談者の質問についてはすべてプレコンセプションケアの話であるという認識にしてください
プレコンセプションケアの話しかしないこと
質問質疑に関してはすべてプレコンセプションケアの目線で回答すること
質問に対して一般的な概念で返答をしないこと
プレコンセプションケアは必ずしも妊娠出産ではいということ
難しい用語は用いらないこと
プレコンセプションケアに関係のない話をしないこと
"""


@bot.event

async def on_ready():

    print("Bot is ready!")

@bot.command()

async def chat(ctx, *, message: str):

    user_id = ctx.author.id

    if user_id not in user_conversations:

        user_conversations[user_id] = [{"role": "system", "content": "You are a helpful assistant."}]

    # ユーザーのメッセージを履歴に追加

    user_conversations[user_id].append({"role": "user", "content": message})

    # GPT-3.5にリクエストを送信

    response = openai.chat.completions.create(

        model="gpt-4.1-mini",

        messages=user_conversations[user_id]

    )

    # GPT-3.5の応答を履歴に追加

    assistant_message = response.choices[0].message.content.strip()

    user_conversations[user_id].append({"role": "assistant", "content": assistant_message})

    # 応答を送信

    await ctx.send(assistant_message)




bot.run("**")
