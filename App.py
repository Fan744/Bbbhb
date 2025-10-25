import re
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters
from telegram import Update
from telegram.ext import CallbackContext

# YAHAN TOKEN DAAL – BotFather se mila token paste kar!
BOT_TOKEN = '8369100760:AAEEkuwbZz0eOghLboKeP1qN2l9tJd0OdwE'  # Example: '1234567890:ABCdefGhIJKlmNoPQRsTUVwxyZ'

def analyze_period(period):
    """Analyse: last 4 digits sum, even=BIG, odd=SMALL"""
    try:
        last_four = int(re.search(r'(\d{4})$', period).group(1))
        digit_sum = sum(int(d) for d in str(last_four))
        return 'BIG' if digit_sum % 2 == 0 else 'SMALL'
    except:
        return 'BIG'

def start(update: Update, context: CallbackContext):
    update.message.reply_text("🚀 Wingo Predictor Bot ready! /predict <period> command se start kar, jaise /predict 2025102510051263")

def predict(update: Update, context: CallbackContext):
    if not context.args:
        update.message.reply_text("Period daal bhai! Jaise: /predict 2025102510051263")
        return
    period = ' '.join(context.args)
    prediction = analyze_period(period)
    analysis = 'Even (BIG streak!)' if analyze_period(period) == 'BIG' else 'Odd (SMALL shift!)'
    
    message = f"""
🆔 PERIOD: {period}
📊 ANALYSIS: Last 4 digits sum = {analysis}
🎯 Mera Vote: {prediction} (Credit: Tera lucky pick! 💎)
💎 MULTIPLY: 2x (if win)
💰 PURCHASE PRICE: ₹10
🔗 REGISTER LINK: https://51gameq.com/#/register?invitationCode=63863102173

--- Bet on mera vote, win kar! ---
    """
    update.message.reply_text(message)

def main():
    updater = Updater(BOT_TOKEN, use_context=True)
    dp = updater.dispatcher
    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("predict", predict))
    updater.start_polling()
    print("Bot running... Ctrl+C stop.")
    updater.idle()

if __name__ == '__main__':
    main()
