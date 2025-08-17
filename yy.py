from telebot import *
import sqlite3
import time
from yt_dlp import YoutubeDL
import os
from telebot.types import *
from instagrapi import Client
cl=Client()
myid=6960497713
acont='emamii.fatemehh'
pas='m9033462411@mm'
dump=acont+'.json'
cl.load_settings(dump)
cl.login(acont,pas)
try:
    db = sqlite3.connect('Databas.db')
    dt=db.cursor()
    dt.execute(
    '''create table costome(
        id int primary key ,
        namee varchar(50),
        token int default 30
        )''')
    db.close()
except:
    pass
bot=TeleBot('8337423126:AAEmmd1cXgZ0s5IV_Ot00ENoB9LklY6Imi8')
markup=ReplyKeyboardMarkup(row_width=2,resize_keyboard=True)
listbuten=['پشتیبانی 🤵‍♂','حساب کاربری 👤','دانلود عکس🌄','دانلود ویدیو📹','دانلود استوری📹']
markup.add('پشتیبانی 🤵‍♂','حساب کاربری 👤','زیر مجموعه گیری و دریافت سکه🎁','آموزش استفاده در گپ 🧑‍🎓')
markup.add('دانلود عکس🌄','دانلود ویدیو📹','دانلود استوری📹','دانلود از یوتوب🥳')
markup2=ReplyKeyboardMarkup(row_width=2,resize_keyboard=True)
markup2.add('کاربران ربات')
def seke(kodu):
    try:
        db = sqlite3.connect('Databas.db')
        dt=db.cursor()
        re=dt.execute('''SELECT * FROM costome WHERE id = %i'''%(kodu))
        db.commit()
        for i in re:
            token=i[2]
            newtoken=token+10
            dt.execute('''UPDATE costome SET token=%i WHERE id = %i '''%(newtoken,kodu))
            db.commit()
            db.close()
            bot.send_message(kodu,'اورین اورین یکی با لینک شما اومد صد اورین به شما🥳')
    except:
        pass

def data(id):
    try:
        db = sqlite3.connect('Databas.db')
        dt=db.cursor()
        name=str(id.from_user.first_name)
        idd=id.chat.id
        dt.execute('''insert into costome(id,namee,token)
            values(?,?,?)''',(idd,name,30))
        db.commit()
        db.close()
        return True
    except:
        return False
def dowmlodgap(m,linkk):
    try:
        id=m.from_user.id
        if 'reel' in linkk:  
            media_pk = cl.media_pk_from_url(linkk)
            video=cl.video_download(media_pk)
            with open(video,'rb') as v:
                bot.send_video(m.chat.id,v)
            os.remove(video)
            db = sqlite3.connect('Databas.db')
            dt=db.cursor()
            re=dt.execute('''SELECT * FROM costome WHERE id = %i'''%(id))
            db.commit()
            for i in re:
                token=i[2]
            if token == 0:
                bot.send_message(id,"دیگه سکه نداری 😂")
            newtoken=token-1
            dt.execute('''UPDATE costome SET token=%i WHERE id = %i '''%(newtoken,id))
            db.commit()
            db.close()
        elif 'youtube.com' in linkk or 'youtu.be' in linkk:
            chat_id = m.chat.id

            bot.send_message(chat_id, "درحال دانلود")

            output_template = f"downloads/{chat_id}_video.%(ext)s"
            ydl_opts = {
                'format': 'best[height<=360]',  
                'outtmpl': output_template,
                'quiet': True
        }


            try:
                with YoutubeDL(ydl_opts) as ydl:
                    info = ydl.extract_info(linkk, download=True)
                    filename = ydl.prepare_filename(info)

                with open(filename, 'rb') as f:
                    bot.send_video(chat_id, f,timeout=300)

                os.remove(filename)
                db = sqlite3.connect('Databas.db')
                dt=db.cursor()
                idd=id
                re=dt.execute('''SELECT * FROM costome WHERE id = %i'''%(id))
                db.commit()
                for i in re:
                    token=i[2]
                if token == 0:
                    bot.send_message(id,"دیگه سکه نداری 😂")
                newtoken=token-5
                dt.execute('''UPDATE costome SET token=%i WHERE id = %i '''%(newtoken,id))
                db.commit()
                db.close()

            except Exception as e:
                bot.send_message(chat_id, f"❌\n{str(e)}")


        elif 'stories' in linkk:
            cl.load_settings(dump)
            cl.login(acont,pas)
            media_pk = cl.story_pk_from_url(linkk)
            video=cl.story_download(media_pk)
            with open(video,'rb') as v:
                bot.send_video(m.chat.id,v)
            os.remove(video)
            db = sqlite3.connect('Databas.db')
            dt=db.cursor()
            idd=id
            re=dt.execute('''SELECT * FROM costome WHERE id = %i'''%(id))
            db.commit()
            for i in re:
                token=i[2]
            if token == 0:
                    bot.send_message(id,"دیگه سکه نداری 😂")
            newtoken=token-1
            dt.execute('''UPDATE costome SET token=%i WHERE id = %i '''%(newtoken,id))
            db.commit()
            db.close()
        elif 'instagram.com/p/' in linkk :
            cl.load_settings(dump)
            cl.login(acont,pas)
            media_pk = cl.media_pk_from_url(linkk)
            video=cl.photo_download(media_pk)
            with open(video,'rb') as v:
                bot.send_photo(m.chat.id,v)
            os.remove(video)
            db = sqlite3.connect('Databas.db')
            dt=db.cursor()
            idd=id
            re=dt.execute('''SELECT * FROM costome WHERE id = %i'''%(id))
            db.commit()
            for i in re:
                token=i[2]
            if token == 0:
                bot.send_message(id,"دیگه سکه نداری 😂")
            newtoken=token-1
            dt.execute('''UPDATE costome SET token=%i WHERE id = %i '''%(newtoken,id))
            db.commit()
            db.close()


    except:
        bot.reply_to(m,'برق رفته دان نمیشه برو نیم ساعت دیگ بیا🔪😂')


def downlod_video(id,linkk):
    try:    
        media_pk = cl.media_pk_from_url(linkk)
        video=cl.video_download(media_pk)
        with open(video,'rb') as v:
            bot.send_video(id,v)
        os.remove(video)
        db = sqlite3.connect('Databas.db')
        dt=db.cursor()
        idd=id
        re=dt.execute('''SELECT * FROM costome WHERE id = %i'''%(idd))
        db.commit()
        for i in re:
            token=i[2]
        if token == 0:
            bot.send_message(id,"دیگه سکه نداری 😂")
        newtoken=token-1
        dt.execute('''UPDATE costome SET token=%i WHERE id = %i '''%(newtoken,idd))
        db.commit()
        db.close()
    except:
        bot.send_message(id,'برق رفته دان نمیشه برو نیم ساعت دیگ بیا🔪😂')
def downlod_photo(id,linkk):
    try:

        cl.load_settings(dump)
        cl.login(acont,pas)
        media_pk = cl.media_pk_from_url(linkk)
        video=cl.photo_download(media_pk)
        with open(video,'rb') as v:
            bot.send_photo(id,v)
        os.remove(video)
        db = sqlite3.connect('Databas.db')
        dt=db.cursor()
        idd=id
        re=dt.execute('''SELECT * FROM costome WHERE id = %i'''%(idd))
        db.commit()
        for i in re:
            token=i[2]
        if token == 0:
            bot.send_message(id,"دیگه سکه نداری 😂")
        newtoken=token-1
        dt.execute('''UPDATE costome SET token=%i WHERE id = %i '''%(newtoken,idd))
        db.commit()
        db.close()
    except:
        bot.send_message(id,'برق رفته دان نمیشه برو نیم ساعت دیگ بیا🔪😂')

def downlod_story(id,linkk):
    try:

        cl.load_settings(dump)
        cl.login(acont,pas)
        media_pk = cl.story_pk_from_url(linkk)
        video=cl.story_download(media_pk)
        with open(video,'rb') as v:
            bot.send_video(id,v)
        os.remove(video)
        db = sqlite3.connect('Databas.db')
        dt=db.cursor()
        idd=id
        re=dt.execute('''SELECT * FROM costome WHERE id = %i'''%(idd))
        db.commit()
        for i in re:
            token=i[2]
        if token == 0:
            bot.send_message(id,"دیگه سکه نداری 😂")
        newtoken=token-1
        dt.execute('''UPDATE costome SET token=%i WHERE id = %i '''%(newtoken,idd))
        db.commit()
        db.close()
    except:
        bot.send_message(id,'برق رفته دان نمیشه برو نیم ساعت دیگ بیا🔪😂')


@bot.message_handler(commands=['start'])
def srtrt(message):

    bot.send_message(message.chat.id,'''🔹 ✨ سلام دوست عزیز! به ربات DownloaderPersian خوش اومدی! 🎉🎊

🚀 با این ربات، می‌تونی خیلی راحت هر محتوایی رو از اینستاگرام دانلود کنی! 📥📸🎥

🔹 چطور استفاده کنم؟ 🤔
📌 پست‌ها | ریلز ها: لینک پست اینستاگرام رو 📋 کپی کن و اینجا ارسال کن، ما عکس یا ویدئو هاشو برات می‌فرستیم! 📤

❤️ از همراهی شما ممنونیم! امیدواریم لذت ببری! 🚀💙''',reply_markup=markup)

    if data(message) == True:
        token=str(message.text)
        kod=token.split()
        if len(kod) > 1:
            kodu=kod[1]
            kodu=int(kodu)
            print(kodu)
            seke(kodu)


@bot.message_handler(func=lambda m: 'download' in m.text)
def handgap(m):
    data(m)
    bot.reply_to(m,'وایس دان میکنم الان نتم خرابه')
    link=m.text
    dowmlodgap(m,link)
@bot.message_handler(commands=['admin'])
def admin(message):
    if message.chat.id==myid:
        bot.send_message(myid,'سلام اقا رضا با دکمه زیر میتونی لیست کاربران رو ببینی',reply_markup=markup2)
@bot.message_handler(func=lambda m: m.text=='کاربران ربات')
def adminu(m):
    if m.chat.id==myid:
        db = sqlite3.connect('Databas.db')
        dt=db.cursor()
        idd=id
        re=dt.execute('''SELECT * FROM costome''')
        db.commit()
        cont=0
        for i in re:
            bot.send_message(myid,f'کاربر{i}')
            cont+=1
        bot.send_message(myid,f'تعداد کل کاربران{cont}')
        db.close()
@bot.message_handler(func= lambda m: m.text=='زیر مجموعه گیری و دریافت سکه🎁')
def seeke(m):
    bot.send_message(m.chat.id,f'''
از طریق این لینک هرکسی استارت بزنه ۱۰ تا سکه بهت اضافه میشه😌🎁
https://t.me/DownloaderPersianbot?start={m.from_user.id}
''')
@bot.message_handler(func= lambda m: m.text=='آموزش استفاده در گپ 🧑‍🎓')
def amozesh(m):
    bot.send_message(m.chat.id,'''🧑‍💻برای استفاده در گپ ابتدا باید ربات رو توی گپ اضافه کنید و بعد توی پیام اول کلمه download و بعد لینک رو میزارید 
مثال:
download 
https://www.instagram.com/p/C7MXJfxNQve/?igsh=c3NpNXZucnhhajly''')
@bot.message_handler(func= lambda m: m.text=='دانلود ویدیو📹')
def buten(m):
    a=bot.reply_to(m,text='بفرس لینکو🔪')
    bot.register_next_step_handler(a,dlink)
def dlink(m):
    link=m.text
    id=m.chat.id
    downlod_video(id,link)
@bot.message_handler(func= lambda m: m.text=='دانلود از یوتوب🥳')
def buten(m):
    a=bot.reply_to(m,text='بفرس لینکو🔪')
    bot.register_next_step_handler(a,download_360p)
def download_360p(m):
    url = m.text
    if 'youtube.com' in url or 'youtu.be' in url:
        chat_id = m.chat.id

        bot.send_message(chat_id, "درحال دانلود")

        output_template = f"downloads/{chat_id}_video.%(ext)s"
        ydl_opts = {
            'format': 'best[height<=360]',  
            'outtmpl': output_template,
            'quiet': True
    }


        try:
            with YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                filename = ydl.prepare_filename(info)

            with open(filename, 'rb') as f:
                bot.send_video(chat_id, f,timeout=300)

            os.remove(filename)
        except Exception as e:
            bot.send_message(chat_id, f"❌\n{str(e)}")

        

@bot.message_handler(func= lambda m: m.text=='دانلود استوری📹')
def buten(m):
    a=bot.reply_to(m,text='بفرس لینکو🔪')
    bot.register_next_step_handler(a,slink)
def slink(m):
    link=m.text
    id=m.chat.id
    downlod_story(id,link)
@bot.message_handler(func= lambda m: m.text=='دانلود عکس🌄')
def buten(m):
    a=bot.reply_to(m,text='بفرس لینکو🔪')
    bot.register_next_step_handler(a,potho_link)
def potho_link(m):
    link=m.text
    id=m.chat.id
    downlod_photo(id,link)
@bot.message_handler(func= lambda m: m.text=='حساب کاربری 👤')
def buten(m):
    try:
        db = sqlite3.connect('Databas.db')
        dt=db.cursor()
        name=str(m.from_user.first_name)
        idd=m.chat.id

        re=dt.execute('''SELECT * FROM costome WHERE id = %i '''%(idd))
        db.commit()
        for i in re:
            token=i[2]
        db.close()
        
        bot.send_message(idd,'''
نام کاربری 👤 : %s
آیدی عددی 🔢: %i
تعداد سکه ها🥳🥳 : %i

'''%(name,idd,token))
    except :
        pass

@bot.message_handler(func= lambda m: m.text=='پشتیبانی 🤵‍♂')
def buten(m):
    bot.send_message(m.chat.id,'''
پشتیبانی 👤🧑‍💻
مدیر ربات :@Reza234_88
سازنده :@Amirpython2025
''')

bot.infinity_polling(skip_pending=True)