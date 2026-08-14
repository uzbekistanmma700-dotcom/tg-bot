from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
                            

start_button = ReplyKeyboardMarkup(
    keyboard =[
        [ KeyboardButton(text="Menu"), KeyboardButton(text="Tillar")],
        [ KeyboardButton(text="Aloqa")], [KeyboardButton(text="Sevimlilar")]
    ], 
    resize_keyboard=True
)

menu_button = ReplyKeyboardMarkup(
    keyboard =[
        [ KeyboardButton(text="Osh 🍽" , style="primary"), KeyboardButton(text="Sho'rva 🍲" , style="primary")],
        [ KeyboardButton(text="Manti 🥟" , style="success"), KeyboardButton(text="Shashlik 🍢" , style="success")],
        [KeyboardButton(text="Back ⬅️", style="danger")]
    ] , resize_keyboard=True
)

phone_button = ReplyKeyboardMarkup(
    keyboard = [
        [KeyboardButton(text="Telefon raqamni ulashish" , request_contact=True)]
    ] , resize_keyboard=True , one_time_keyboard=True
)
# languange_button = ReplyKeyboardMarkup(
#     keyboard= [
#         [KeyboardButton(text="Uzbek tili"), KeyboardButton(text="Rus tili")],
#         [KeyboardButton(text="Ingliz tili"), KeyboardButton(text="Tojik tili")],
#         [KeyboardButton(text="Back ⬅️")]
#     ] , resize_keyboard=True
# )

