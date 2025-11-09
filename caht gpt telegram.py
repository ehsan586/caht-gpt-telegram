import logging
from telegram import Update
from telegram.ext import ApplicationBuilder,ContextTypes,MessageHandler,filters
from transformers import pipeline
from deep_translator import GoogleTranslator

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

generator=pipeline("text-generation",model="gpt2-xl", device=0)
translat=GoogleTranslator(source="auto",target="en")

async def chat_gpt(update=Update,context=ContextTypes.DEFAULT_TYPE):
    text=update.message.text
    try:
        text_en=translat.translate(text)
        
        response_en=generator(text_en,max_length=150, temperature=0.7,num_return_sequences=1)[0]["generated_text"]
        
        translat_fa=GoogleTranslator(source="en",target="fa")
        
        response_fa=translat_fa.translate(response_en)
        
        await update.message.reply_text(response_fa)
    except Exception as e:
        await update.message.reply_text(f"خطا رخ داد: {str(e)}")



application=ApplicationBuilder().token("7930450498:AAERNCpAKiprNUsyo3ddJ8ZytC70MMX9V4I").build()

mh=MessageHandler(filters.TEXT & ~filters.COMMAND ,chat_gpt )
application.add_handler(mh)

application.run_polling()