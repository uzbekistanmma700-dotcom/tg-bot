from aiogram.types import InlineKeyboardMarkup , InlineKeyboardButton , WebAppInfo

inline_button = InlineKeyboardMarkup(
    inline_keyboard= [
        [   InlineKeyboardButton(text="Menu 🔰" , callback_data="Menu") , 
            InlineKeyboardButton(text="Aloqa 📞" , callback_data="Aloqa")
        ] ,
        [
            InlineKeyboardButton(text="Tillar 🌐" , callback_data="Tillar") 
        ] ,

        [  
             InlineKeyboardButton(text="Dasturlar" , callback_data="dasturlar")
        ] , 
        [  
             InlineKeyboardButton(text="Register📋" , callback_data="register")
        ]
     ]
)

languange_button = InlineKeyboardMarkup(
       inline_keyboard= [
        [  
           InlineKeyboardButton(text="Uzbek tili 🇺🇿" , callback_data="uzbek" , style="primary")
        ] ,

        [
         InlineKeyboardButton(text="Ingliz tili 🇺🇸" , callback_data="english" , style="danger")
        ] ,

        [
         InlineKeyboardButton(text="Rus tili 🇷🇺" , callback_data="russian" , style="success")
        ]
     ]
)


dasturlar_button_1 = InlineKeyboardMarkup(
    inline_keyboard= [
        [
           InlineKeyboardButton(text="You tube " , web_app=WebAppInfo(url="https://www.youtube.com/") , style="danger")
        ] , 
        
        [
           InlineKeyboardButton(text="Big Lavash" , web_app=WebAppInfo(url="https://yukber.uz/uz/Big_Lavash_uz") , style="primary")
        ] , 

        [
            InlineKeyboardButton(text="Samarqand Osh Markazi" , web_app=WebAppInfo(url="https://www.afisha.uz/uz/tourism/2025/05/12/samarqand-osh") ,style="success" )
        ] ,

        [
            InlineKeyboardButton(text="Yaxna Ichimliklar" , web_app=WebAppInfo(url="https://www.prom.uz/uz/section/napitki/") , style="danger")
        ]
    ]
)

savat_osh = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="🛒 Savatga qo'shish", callback_data="savat_osh")]
    ]
)

savat_shorva = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="🛒 Savatga qo'shish", callback_data="savat_shorva")]
    ]
)

savat_shashlik = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="🛒 Savatga qo'shish", callback_data="savat_shashlik")]
    ]
)

savat_manti = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="🛒 Savatga qo'shish", callback_data="savat_manti")]
    ]
)

