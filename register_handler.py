from aiogram import F, Router
from aiogram.types import Message, CallbackQuery, FSInputFile
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
import re

from buttons import start_button, menu_button, phone_button

from inline import (
    languange_button,
    savat_osh,
    savat_shorva,
    savat_shashlik,
    savat_manti,
)

# 1. States (FSM Holatlari) - Hamma maydonlar ketma-ketligi
class RegisterState(StatesGroup):
    ism = State()
    familya = State()
    sharif = State()
    yosh = State()               # Yangi (Yosh)
    jins = State()               # Yangi (Jins)
    viloyat = State()             # Yangi (Viloyat)
    shahar_tuman = State()        # Yangi (Shahar yoki tuman)
    telefon = State()            # Telefon raqam
    email = State()              # Yangi (Email manzil)
    pasport = State()            # Yangi (Pasport seriya raqami)
    rasm = State()               # Rasm (Faqat shaxsiy rasm)
    video = State()              # Video (15-30 soniyali tanishtiruv)
    audio = State()              # Yangi (Audio fayl)
    document = State()           # Hujjat (PDF yoki DOCX)
    
r_router = Router()

# ================= REGISTRATSIYA BOSHLANISHI =================

@r_router.callback_query(F.data == 'register')
async def register_cmd(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    xabar = 'Ismingizni yozing:'
    await callback.message.answer(xabar)
    await state.set_state(RegisterState.ism)


@r_router.message(RegisterState.ism)
async def get_user_ism(message: Message, state: FSMContext):
    text = message.text
    if not len(text) > 2:
        return await message.answer("Iltimos ismni uzunroq kiriting")
    if not text.isalpha():
        return await message.answer("Iltimos son emas harf orqali ism kiriting")

    await state.update_data(ism=text)
    xabar = f'{text} saqlandi!\nFamiliyangizni yozing:'
    await message.answer(xabar)
    await state.set_state(RegisterState.familya)


@r_router.message(RegisterState.familya)
async def get_user_familya(message: Message, state: FSMContext):
    text = message.text
    if not len(text) > 5:
        return await message.answer("Iltimos familyani uzoqroq kiriting")

    if not text.isalpha():
        return await message.answer("Iltimos son emas harf orqali familya kiriting")
    
    if not (text.endswith("eva") or text.endswith("ova") or text.endswith("ev") or text.endswith("ov")):
        return await message.answer("Familya noto'g'ri yozildi")

    await state.update_data(familya=text)
    xabar = f"{text} saqlandi!\nSharifingizni kiriting:"
    await message.answer(xabar)
    await state.set_state(RegisterState.sharif)


@r_router.message(RegisterState.sharif)
async def get_user_sharif(message: Message, state: FSMContext):
    text = message.text
    if len(text) < 5:
        return await message.answer("Sharif kamida 5 ta harfdan iborat bo'lishi kerak")

    if not (
        text.endswith("vich") or
        text.endswith("ovna") or
        text.endswith("o'g'li") or
        text.endswith("qizi")
    ):
        return await message.answer(
            "Sharif 'vich', 'ovna', 'o'g'li' yoki 'qizi' bilan tugashi kerak"
        )

    await state.update_data(sharif=text)
    # Rasm 1 dagi 5-band: Yoshni kiritish so'raladi
    xabar = "Yoshingizni kiriting (Faqat sonlarda, 16-80 oralig'ida):"
    await message.answer(xabar)
    await state.set_state(RegisterState.yosh)


# 5. Yosh (Faqat sonlardan iborat va 16-80 oralig'ida)
@r_router.message(RegisterState.yosh)
async def get_user_yosh(message: Message, state: FSMContext):
    text = message.text
    if not text.isdigit():
        return await message.answer("Yosh faqat sonlardan iborat bo'lishi kerak!")
    
    yosh = int(text)
    if yosh < 16 or yosh > 80:
        return await message.answer("Yosh 16 va 80 oralig'ida bo'lishi kerak.")

    await state.update_data(yosh=yosh)
    # Rasm 1 dagi 6-band: Jinsni so'rash
    xabar = "Jinsingizni kiriting (Erkak yoki Ayol):"
    await message.answer(xabar)
    await state.set_state(RegisterState.jins)


# 6. Jins (Faqat Erkak yoki Ayol bo'lishi kerak)
@r_router.message(RegisterState.jins)
async def get_user_jins(message: Message, state: FSMContext):
    text = message.text.strip().capitalize()
    if text not in ["Erkak", "Ayol"]:
        return await message.answer("Iltimos, faqat quyidagi qiymatlardan birini kiriting:\n- Erkak\n- Ayol")

    await state.update_data(jins=text)
    # Rasm 1 dagi 7-band: Viloyat
    xabar = "Viloyatingizni kiriting (Kamida 3 ta belgidan iborat bo'lsin):"
    await message.answer(xabar)
    await state.set_state(RegisterState.viloyat)


# 7. Viloyat (Kamida 3 ta belgi)
@r_router.message(RegisterState.viloyat)
async def get_user_viloyat(message: Message, state: FSMContext):
    text = message.text.strip()
    if len(text) < 3:
        return await message.answer("Viloyat nomi kamida 3 ta belgidan iborat bo'lishi kerak!")

    await state.update_data(viloyat=text)
    # Rasm 1 dagi 8-band: Shahar yoki tuman
    xabar = "Shahar yoki tumaningizni kiriting (Kamida 3 ta belgidan iborat bo'lsin):"
    await message.answer(xabar)
    await state.set_state(RegisterState.shahar_tuman)


# 8. Shahar yoki tuman (Kamida 3 ta belgi)
@r_router.message(RegisterState.shahar_tuman)
async def get_user_shahar_tuman(message: Message, state: FSMContext):
    text = message.text.strip()
    if len(text) < 3:
        return await message.answer("Shahar yoki tuman nomi kamida 3 ta belgidan iborat bo'lishi kerak!")

    await state.update_data(shahar_tuman=text)
    # Rasm 1 dagi 9-band: Telefon raqam (+998XXXXXXXXX formatida yoki Contact tugmasi)
    xabar = "Telefon raqamingizni kiriting (+998XXXXXXXXX formatida yoki tugma orqali yuboring):"
    await message.answer(xabar, reply_markup=phone_button)
    await state.set_state(RegisterState.telefon)


# 9. Telefon raqam
@r_router.message(RegisterState.telefon)
async def get_user_telefon(message: Message, state: FSMContext):
    if message.contact:
        phone = message.contact.phone_number
        # Contact formatini to'g'irlash (ba'zida + belgisi bo'lmasligi mumkin)
        if not phone.startswith('+'):
            phone = '+' + phone
        await state.update_data(telefon=phone)
    elif message.text:
        text = message.text.strip()
        # Regex orqali +998 va ketidan aynan 9 ta raqam borligini tekshiramiz
        if not re.match(r"^\+998\d{9}$", text):
            return await message.answer("Telefon raqami formati noto'g'ri! Format: +998XXXXXXXXX")
        await state.update_data(telefon=text)
    else:
        return await message.answer("Iltimos, telefon raqamingizni kiriting yoki kontaktni ulashing.")

    # Rasm 1 dagi 10-band: Email manzil
    xabar = "Email manzilingizni kiriting (Masalan: example@gmail.com):"
    await message.answer(xabar)
    await state.set_state(RegisterState.email)


# 10. Email manzil (To'g'ri email formati tekshiruvi bilan)
@r_router.message(RegisterState.email)
async def get_user_email(message: Message, state: FSMContext):
    text = message.text.strip()
    # Sodda email regex tekshiruvi
    email_regex = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    if not re.match(email_regex, text):
        return await message.answer("Noto'g'ri email formati! Masalan: example@gmail.com formatida kiriting.")

    await state.update_data(email=text)
    # Rasm 2 dagi 11-band: Pasport seriya raqami
    xabar = "Pasport seriya raqamingizni kiriting (Format: AB1234567 - Ikki harf va yetti sondan iborat bo'lsin):"
    await message.answer(xabar)
    await state.set_state(RegisterState.pasport)


# 11. Pasport seriya raqami
@r_router.message(RegisterState.pasport)
async def get_user_pasport(message: Message, state: FSMContext):
    text = message.text.strip().upper()
    # Ikki harf va yetti son regex tekshiruvi
    if not re.match(r"^[A-Z]{2}\d{7}$", text):
        return await message.answer("Pasport seriya raqami noto'g'ri kiritildi! Format: AB1234567")

    await state.update_data(pasport=text)
    # Rasm 2 dagi 12-band: Rasm yuborish
    xabar = "Pasport uslubidagi shaxsiy rasmingizni yuboring (Faqat Photo qabul qilinadi):"
    await message.answer(xabar)
    await state.set_state(RegisterState.rasm)


# 12. Rasm (Faqat rasm qabul qilinadi)
@r_router.message(RegisterState.rasm)
async def get_user_rasm(message: Message, state: FSMContext):
    if not message.photo:
        return await message.answer("Iltimos, faqat rasm (photo) yuboring!")

    await state.update_data(rasm=message.photo[-1].file_id)
    # Rasm 2 dagi 13-band: Video yuborish (15-30 soniya)
    xabar = "15-30 soniyalik o'zingizni tanishtirish videosini yuboring (Faqat Video qabul qilinadi):"
    await message.answer(xabar)
    await state.set_state(RegisterState.video)


# 13. Video (Faqat video qabul qilinadi, davomiyligi 15-30 soniya bo'lishi tavsiya qilinadi)
@r_router.message(RegisterState.video)
async def get_user_video(message: Message, state: FSMContext):
    if not message.video:
        return await message.answer("Iltimos, faqat video yuboring!")
    
    # Video davomiyligini tekshirish (ixtiyoriy, lekin rasmda 15-30 soniya deb yozilgan)
    duration = message.video.duration
    if duration < 15 or duration > 30:
         await message.answer("Video davomiyligi 15-30 soniya oralig'ida bo'lishi tavsiya etiladi. Biroq, video qabul qilindi.")

    await state.update_data(video=message.video.file_id)
    # Rasm 2 dagi 14-band: Audio yuborish
    xabar = "O'zingiz yoqtirgan qo'shiqning audio faylini yuboring (Voice message emas, aynan Audio formatda):"
    await message.answer(xabar)
    await state.set_state(RegisterState.audio)


# 14. Audio (Voice message emas, aynan Audio (music) fayl bo'lishi kerak)
@r_router.message(RegisterState.audio)
async def get_user_audio(message: Message, state: FSMContext):
    if not message.audio:
        return await message.answer("Iltimos, faqat audio fayl yuboring (Voice message emas, aynan Audio shaklida)!")

    await state.update_data(audio=message.audio.file_id)
    # Rasm 2 dagi 15-band: Hujjat (PDF yoki DOCX)
    xabar = "CV (Resume) yoki Diplom/Sertifikat faylini yuboring (Faqat PDF yoki DOCX formatida):"
    await message.answer(xabar)
    await state.set_state(RegisterState.document)


# 15. Hujjat (Faqat PDF va DOCX qabul qilinadi)
@r_router.message(RegisterState.document)
async def get_user_document(message: Message, state: FSMContext):
    if not message.document:
        return await message.answer("Iltimos, faqat hujjat (Document) yuboring!")

    file_name = message.document.file_name.lower()
    if not (file_name.endswith('.pdf') or file_name.endswith('.docx')):
        return await message.answer("Faqat PDF (.pdf) yoki DOCX (.docx) formatidagi hujjatlar qabul qilinadi!")

    await state.update_data(document=message.document.file_id)

    # Barcha ma'lumotlarni yig'ib olish
    malumotlar = await state.get_data()

    ism = malumotlar.get('ism')
    familya = malumotlar.get('familya')
    sharif = malumotlar.get("sharif")
    yosh = malumotlar.get('yosh')
    jins = malumotlar.get('jins')
    viloyat = malumotlar.get('viloyat')
    shahar_tuman = malumotlar.get('shahar_tuman')
    telefon = malumotlar.get('telefon')
    email = malumotlar.get('email')
    pasport = malumotlar.get('pasport')

    rasm = malumotlar.get('rasm')
    video = malumotlar.get('video')
    audio = malumotlar.get('audio')
    document = malumotlar.get('document')

    # To'liq ma'lumotlar matni
    xabar = f"""
📋 **Ro'yxatdan o'tgan ma'lumotlar:**

👤 **F.I.SH:** {familya} {ism} {sharif}
🎂 **Yosh:** {yosh}
🚻 **Jins:** {jins}
📍 **Manzil:** {viloyat} viloyati, {shahar_tuman}
📞 **Telefon:** {telefon}
📧 **Email:** {email}
💳 **Pasport:** {pasport}
"""

    # Medialarni foydalanuvchiga qaytarish
    await message.answer_photo(photo=rasm, caption="Siz yuborgan shaxsiy rasm")
    await message.answer_video(video=video, caption="Siz yuborgan tanishtiruv videosi")
    await message.answer_audio(audio=audio, caption="Siz yuborgan sevimli qo'shiq")
    await message.answer_document(document=document, caption="Siz yuborgan hujjat (CV/Diplom)")

    await message.answer(xabar, parse_mode="Markdown")
    await state.clear()


# ================= REPLY BUTTONS =================

@r_router.message(F.text == "Menu")
async def menu_cmd(message: Message):
    await message.answer(
        "Menu bo'limi",
        reply_markup=menu_button
    )


@r_router.message(F.text == "Aloqa")
async def aloqa_cmd(message: Message):
    await message.answer(
        "Adminga murojaat qiling:\n"
        "@yuldoshov_sardor\n"
        "+998994458287"
    )


@r_router.message(F.text == "Tillar")
async def tillar_cmd(message: Message):
    await message.answer(
        "Tilni tanlang",
        reply_markup=languange_button
    )


@r_router.message(F.text == "Sevimlilar")
async def sevimli_cmd(message: Message):
    await message.answer(
        "Hozircha sevimlilar bo'sh."
    )


@r_router.message(F.text == "Back ⬅️")
async def back_cmd(message: Message):
    await message.answer(
        "Bosh menyu",
        reply_markup=start_button
    )


# ================= INLINE CALLBACKS =================

@r_router.callback_query(F.data == "Aloqa")
async def aloqa_inline(callback: CallbackQuery):
    await callback.message.answer(
        "Adminga murojaat qiling:\n"
        "@yuldoshov_sardor\n"
        "+998994458287"
    )
    await callback.answer()


@r_router.callback_query(F.data == "Tillar")
async def tillar_inline(callback: CallbackQuery):
    await callback.message.answer(
        "Tilni tanlang",
        reply_markup=languange_button
    )
    await callback.answer()


# ================= TAOMLAR =================

@r_router.message(F.text == "Osh 🍽")
async def osh_cmd(message: Message):
    photo = FSInputFile("images/osh.png")
    caption = (
        "Asrlar osha avloddan-avlodga o'tib kelayotgan milliy taomimiz — osh.\n\n"
        "Yumshoq qo'y go'shti, sabzi va devzira guruchidan tayyorlangan."
    )
    await message.answer_photo(
        photo=photo,
        caption=caption,
        reply_markup=savat_osh
    )


@r_router.message(F.text == "Sho'rva 🍲")
async def shorva_cmd(message: Message):
    photo = FSInputFile("images/shorva.png")
    caption = (
        "Mazali milliy sho'rva.\n\n"
        "Go'sht va sabzavotlardan tayyorlangan."
    )
    await message.answer_photo(
        photo=photo,
        caption=caption,
        reply_markup=savat_shorva
    )


@r_router.message(F.text == "Manti 🥟")
async def manti_cmd(message: Message):
    photo = FSInputFile("images/manti.png")
    caption = (
        "Bug'da pishirilgan mazali manti.\n\n"
        "Mayin qiyma va piyoz bilan tayyorlangan."
    )
    await message.answer_photo(
        photo=photo,
        caption=caption,
        reply_markup=savat_manti
    )


@r_router.message(F.text == "Shashlik 🍢")
async def shashlik_cmd(message: Message):
    photo = FSInputFile("images/shashlik.png")
    caption = (
        "Cho'g'da pishirilgan mazali shashlik.\n\n"
        "Sifatli go'sht va maxsus ziravorlar bilan tayyorlanadi."
    )
    await message.answer_photo(
        photo=photo,
        caption=caption,
        reply_markup=savat_shashlik
    )


# ================= SAVAT =================

@r_router.callback_query(F.data == "savat_osh")
async def savat_osh_cmd(callback: CallbackQuery):
    await callback.answer(
        "Osh savatga qo'shildi ✅",
        show_alert=True
    )


@r_router.callback_query(F.data == "savat_shorva")
async def savat_shorva_cmd(callback: CallbackQuery):
    await callback.answer(
        "Sho'rva savatga qo'shildi ✅",
        show_alert=True
    )


@r_router.callback_query(F.data == "savat_shashlik")
async def savat_shashlik_cmd(callback: CallbackQuery):
    await callback.answer(
        "Shashlik savatga qo'shildi ✅",
        show_alert=True
    )


@r_router.callback_query(F.data == "savat_manti")
async def savat_manti_cmd(callback: CallbackQuery):
    await callback.answer(
        "Manti savatga qo'shildi ✅",
        show_alert=True
    )