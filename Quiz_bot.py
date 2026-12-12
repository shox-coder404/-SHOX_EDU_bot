
import telebot
from telebot import types
import random

TOKEN = "8906727400:AAGfcdCclluCwADGXLMAg9q6loBvNRWj1w0"
bot = telebot.TeleBot(TOKEN)

# ==================================
# 1. SINFLAR BO'YICHA FANLAR
# ==================================

SINF_FANLARI = {
    5: [
        "Ona tili", "Adabiyot", "Rus tili", "Ingliz tili",
        "Tarbiya", "Matematika", "Informatika",
        "Tabiiy fan", "Tarixdan hikoyalar", "Geografiya",
        "Musiqa", "Tasviriy san'at", "Texnologiya",
        "Jismoniy tarbiya"
    ],

    6: [
        "Ona tili", "Adabiyot", "Rus tili", "Ingliz tili",
        "Tarbiya", "Matematika", "Informatika",
        "Tabiiy fan", "Qadimgi dunyo tarixi", "Geografiya",
        "Musiqa", "Tasviriy san'at", "Texnologiya",
        "Jismoniy tarbiya"
    ],

    7: [
        "Ona tili", "Adabiyot", "Rus tili", "Ingliz tili",
        "Tarbiya", "Matematika", "Informatika",
        "O'zbekiston tarixi", "Jahon tarixi",
        "Fizika", "Kimyo", "Biologiya", "Geografiya",
        "Musiqa", "Tasviriy san'at", "Texnologiya",
        "Jismoniy tarbiya"
    ],

    8: [
        "Ona tili", "Adabiyot", "Rus tili", "Ingliz tili",
        "Tarbiya", "Algebra", "Geometriya", "Informatika",
        "O'zbekiston tarixi", "Jahon tarixi",
        "Davlat va huquq asoslari",
        "Fizika", "Kimyo", "Biologiya", "Geografiya",
        "Chizmachilik", "Texnologiya", "Jismoniy tarbiya"
    ],

    9: [
        "Ona tili", "Adabiyot", "Rus tili", "Ingliz tili",
        "Tarbiya", "Algebra", "Geometriya", "Informatika",
        "O'zbekiston tarixi", "Jahon tarixi",
        "Davlat va huquq asoslari",
        "Fizika", "Kimyo", "Biologiya", "Geografiya",
        "Chizmachilik", "Texnologiya", "Jismoniy tarbiya"
    ],

    10: [
        "Ona tili", "Adabiyot", "Rus tili", "Ingliz tili",
        "Tarbiya", "Algebra", "Geometriya", "Informatika",
        "O'zbekiston tarixi", "Jahon tarixi",
        "Davlat va huquq asoslari",
        "Fizika", "Kimyo", "Biologiya", "Geografiya",
        "Iqtisodiy bilim asoslari",
        "Tadbirkorlik asoslari",
        "Jismoniy tarbiya",
        "Chaqiruvga qadar boshlang'ich tayyorgarlik"
    ],

    11: [
        "Ona tili", "Adabiyot", "Rus tili", "Ingliz tili",
        "Tarbiya", "Algebra", "Geometriya", "Informatika",
        "O'zbekiston tarixi", "Jahon tarixi",
        "Davlat va huquq asoslari",
        "Fizika", "Kimyo", "Biologiya",
        "Astronomiya", "Iqtisodiy bilim asoslari",
        "Tadbirkorlik asoslari",
        "Jismoniy tarbiya",
        "Chaqiruvga qadar boshlang'ich tayyorgarlik"
    ]
}

# ==================================
# 2. SAVOLLAR BAZASI
# ==================================
# Format:
# Savol, 4 ta javob, to'g'ri javob raqami

TESTLAR = {
    "Ona tili": [
        ("Ot nimani bildiradi?", ["Harakat", "Shaxs va narsa", "Belgi", "Son"], 1),
        ("Fe'l nimani bildiradi?", ["Harakat", "Rang", "Miqdor", "Narsa"], 0),
        ("Sinonim so'zlar nima?", ["Zid ma'noli", "Ma'nodosh", "Shakldosh", "Qarama-qarshi"], 1),
        ("Gap oxirida so'roq belgisi qachon qo'yiladi?", ["Buyruqda", "So'roqda", "Darakda", "Undovda"], 1),
        ("Sifat nimani bildiradi?", ["Harakat", "Belgini", "Sonni", "Vaqtni"], 1)
    ],

    "Adabiyot": [
        ("Alisher Navoiy kim?", ["Shoir", "Olim", "Sportchi", "Sayyoh"], 0),
        ("G'azal nima?", ["She'r janri", "Roman", "Ertak", "Hikoya"], 0),
        ("Ertak qanday asar?", ["Ilmiy", "Badiiy", "Texnik", "Tarixiy hujjat"], 1),
        ("Abdulla Qodiriy kim?", ["Yozuvchi", "Rassom", "Musiqachi", "Sportchi"], 0),
        ("Maqol nima?", ["Hikmatli so'z", "Roman", "Darslik", "Lug'at"], 0)
    ],

    "Rus tili": [
        ("'Привет' tarjimasi?", ["Xayr", "Salom", "Rahmat", "Iltimos"], 1),
        ("'Книга' tarjimasi?", ["Daftar", "Kitob", "Ruchka", "Stol"], 1),
        ("'Школа' tarjimasi?", ["Uy", "Maktab", "Do'kon", "Bog'"], 1),
        ("'Вода' tarjimasi?", ["Suv", "Non", "Sut", "Choy"], 0),
        ("'Красный' tarjimasi?", ["Ko'k", "Qizil", "Oq", "Qora"], 1)
    ],

    "Ingliz tili": [
        ("Apple tarjimasi?", ["Olma", "Nok", "Uzum", "Anor"], 0),
        ("Book tarjimasi?", ["Ruchka", "Kitob", "Daftar", "Stol"], 1),
        ("School tarjimasi?", ["Uy", "Maktab", "Bog'", "Do'kon"], 1),
        ("Water tarjimasi?", ["Suv", "Non", "Sut", "Choy"], 0),
        ("Beautiful tarjimasi?", ["Chiroyli", "Yomon", "Kichik", "Tez"], 0)
    ],

    "Tarbiya": [
        ("Odob nima?", ["Yaxshi xulq", "O'yin", "Sport", "Sayohat"], 0),
        ("Vatan nima?", ["Tug'ilgan yurt", "Maktab", "Ko'cha", "Shahar"], 0),
        ("Do'stlik nimaga asoslanadi?", ["Ishonchga", "Janjalga", "Aldashga", "Yolg'onga"], 0),
        ("Kattalarga qanday munosabatda bo'lish kerak?", ["Hurmat", "Mensimaslik", "Qo'pollik", "Janjal"], 0),
        ("Mas'uliyat nima?", ["Vazifani bajarish", "Vaqtni o'tkazish", "O'yin", "Dam olish"], 0)
    ],

    "Matematika": [
        ("25 + 35 = ?", ["50", "55", "60", "65"], 2),
        ("9 x 6 = ?", ["45", "54", "56", "64"], 1),
        ("144 ning kvadrat ildizi?", ["10", "11", "12", "14"], 2),
        ("100 / 4 = ?", ["20", "25", "30", "40"], 1),
        ("15 x 3 = ?", ["35", "40", "45", "50"], 2)
    ],

    "Algebra": [
        ("2x = 10. x = ?", ["2", "5", "10", "20"], 1),
        ("3² nechaga teng?", ["6", "9", "12", "3"], 1),
        ("x + 7 = 12. x = ?", ["4", "5", "6", "7"], 1),
        ("5x = 25. x = ?", ["2", "4", "5", "10"], 2),
        ("2³ nechaga teng?", ["4", "6", "8", "9"], 2)
    ],

    "Geometriya": [
        ("Uchburchak nechta tomonga ega?", ["2", "3", "4", "5"], 1),
        ("Kvadrat nechta burchakka ega?", ["2", "3", "4", "5"], 2),
        ("To'g'ri burchak necha gradus?", ["45", "60", "90", "180"], 2),
        ("Aylana markazidan chetigacha masofa?", ["Radius", "Diametr", "Perimetr", "Yuza"], 0),
        ("Kvadrat yuzi formulasi?", ["a+a", "a*a", "2a", "4a"], 1)
    ],

    "Informatika": [
        ("Python nima?", ["O'yin", "Dasturlash tili", "Kompyuter", "Brauzer"], 1),
        ("print() nima qiladi?", ["Ma'lumot chiqaradi", "O'chiradi", "Saqlaydi", "Yuklaydi"], 0),
        ("input() nima qiladi?", ["Ma'lumot oladi", "Chizadi", "O'chiradi", "Hisoblaydi"], 0),
        ("Python fayli kengaytmasi?", [".html", ".py", ".jpg", ".mp3"], 1),
        ("Kompyuterning tezkor xotirasi?", ["RAM", "Monitor", "Sichqoncha", "Printer"], 0)
    ],

    "Tabiiy fan": [
        ("Suvning formulasi?", ["CO2", "H2O", "O2", "NaCl"], 1),
        ("Quyosh nima?", ["Yulduz", "Sayyora", "Oy", "Asteroid"], 0),
        ("O'simliklar nima orqali oziqa hosil qiladi?", ["Fotosintez", "Bug'lanish", "Muzlash", "Erish"], 0),
        ("Yerning tabiiy yo'ldoshi?", ["Mars", "Oy", "Quyosh", "Venera"], 1),
        ("Inson nafas olish uchun qaysi gaz kerak?", ["Azot", "Kislorod", "Geliy", "Vodorod"], 1)
    ],

    "Tarixdan hikoyalar": [
        ("Tarix nimani o'rganadi?", ["O'tmishni", "Kelajakni", "Matematikani", "Kimyoni"], 0),
        ("Arxeologlar nimani o'rganadi?", ["Qadimiy topilmalarni", "Yulduzlarni", "Ob-havoni", "O'simliklarni"], 0),
        ("Qadimgi Misr qaysi daryo bo'yida joylashgan?", ["Nil", "Amudaryo", "Sirdaryo", "Volga"], 0),
        ("Piramidalar qaysi davlatda mashhur?", ["Misr", "Xitoy", "Hindiston", "Yaponiya"], 0),
        ("Tarixiy manba nima?", ["O'tmish haqida ma'lumot", "O'yin", "Formula", "Sport turi"], 0)
    ],

    "Qadimgi dunyo tarixi": [
        ("Qadimgi Misr hukmdori qanday atalgan?", ["Fir'avn", "Xon", "Sulton", "Podsho"], 0),
        ("Qadimgi Rim qaysi qit'ada joylashgan?", ["Yevropa", "Afrika", "Avstraliya", "Antarktida"], 0),
        ("Olimpiya o'yinlari qayerda paydo bo'lgan?", ["Yunoniston", "Misr", "Rim", "Xitoy"], 0),
        ("Mesopotamiya qaysi daryolar oralig'ida joylashgan?", ["Dajla va Frot", "Nil va Kongo", "Amu va Sir", "Volga va Don"], 0),
        ("Qadimgi yozuvlardan biri?", ["Mixxat", "Lotin", "Kirill", "Morse"], 0)
    ],

    "O'zbekiston tarixi": [
        ("Amir Temur qachon tug'ilgan?", ["1336", "1405", "1220", "1501"], 0),
        ("Amir Temur tug'ilgan joy?", ["Kesh", "Buxoro", "Xiva", "Toshkent"], 0),
        ("Samarqand qaysi davlatda?", ["O'zbekiston", "Qozog'iston", "Tojikiston", "Turkiya"], 0),
        ("Jaloliddin Manguberdi kim?", ["Tarixiy sarkarda", "Shoir", "Rassom", "Olim"], 0),
        ("O'zbekiston mustaqilligi qachon e'lon qilingan?", ["1991", "1990", "1992", "1989"], 0)
    ],

    "Jahon tarixi": [
        ("BMT qachon tashkil topgan?", ["1945", "1914", "1939", "2000"], 0),
        ("Fransiya poytaxti?", ["Parij", "London", "Rim", "Berlin"], 0),
        ("Birinchi jahon urushi qachon boshlangan?", ["1914", "1939", "1945", "1900"], 0),
        ("Rim qaysi davlat poytaxti?", ["Italiya", "Fransiya", "Germaniya", "Ispaniya"], 0),
        ("Buyuk Xitoy devori qaysi davlatda?", ["Xitoy", "Hindiston", "Yaponiya", "Koreya"], 0)
    ],

    "Geografiya": [
        ("Eng katta okean?", ["Tinch", "Atlantika", "Hind", "Shimoliy Muz"], 0),
        ("Yer yuzidagi eng katta qit'a?", ["Osiyo", "Afrika", "Yevropa", "Avstraliya"], 0),
        ("O'zbekiston poytaxti?", ["Toshkent", "Samarqand", "Buxoro", "Xiva"], 0),
        ("Eng baland tog' tizimi?", ["Himolay", "Ural", "Alp", "And"], 0),
        ("Yerning shakli qanday?", ["Shar shaklida", "Kub", "Tekis", "Uchburchak"], 0)
    ],

    "Fizika": [
        ("Kuch birligi?", ["Metr", "Nyuton", "Sekund", "Kilogram"], 1),
        ("Tezlik formulasi?", ["s/t", "m/v", "F/S", "t/s"], 0),
        ("Tok kuchi birligi?", ["Volt", "Amper", "Vatt", "Om"], 1),
        ("Quvvat birligi?", ["Vatt", "Om", "Metr", "Nyuton"], 0),
        ("Vaqt birligi?", ["Metr", "Sekund", "Nyuton", "Volt"], 1)
    ],

    "Kimyo": [
        ("Kislorod belgisi?", ["K", "O", "H", "C"], 1),
        ("Osh tuzi formulasi?", ["NaCl", "H2O", "CO2", "O2"], 0),
        ("Vodorod belgisi?", ["O", "C", "H", "N"], 2),
        ("Temir belgisi?", ["Au", "Fe", "Ag", "Cu"], 1),
        ("Karbonat angidrid formulasi?", ["CO2", "H2O", "NaCl", "O2"], 0)
    ],

    "Biologiya": [
        ("Fotosintez qayerda sodir bo'ladi?", ["Bargda", "Ildizda", "Gulda", "Mevada"], 0),
        ("Inson nafas olish organi?", ["Yurak", "O'pka", "Jigar", "Buyrak"], 1),
        ("Insonda nechta yurak bor?", ["1", "2", "3", "4"], 0),
        ("DNK nima saqlaydi?", ["Irsiy axborot", "Suv", "Havo", "Yog'"], 0),
        ("Biologiya nimani o'rganadi?", ["Tirik organizmlarni", "Tog'larni", "Sonlarni", "Sayyoralarni"], 0)
    ],

    "Davlat va huquq asoslari": [
        ("Konstitutsiya nima?", ["Asosiy qonun", "Ertak", "Roman", "Lug'at"], 0),
        ("O'zbekiston davlat tili?", ["O'zbek tili", "Rus tili", "Ingliz tili", "Arab tili"], 0),
        ("Qonunlarga kimlar amal qilishi kerak?", ["Barcha fuqarolar", "Faqat o'quvchilar", "Faqat o'qituvchilar", "Hech kim"], 0),
        ("Davlat ramzlaridan biri?", ["Bayroq", "Daftar", "Kitob", "Qalam"], 0),
        ("Fuqarolik nima?", ["Davlat bilan huquqiy aloqa", "Sport turi", "Kasb", "O'yin"], 0)
    ],

    "Musiqa": [
        ("Musiqada tovushlar ketma-ketligi nima deyiladi?", ["Kuy", "Rasm", "Matn", "Formula"], 0),
        ("Do, re, mi nimani bildiradi?", ["Nota nomlari", "Ranglar", "Sonlar", "Harflar"], 0),
        ("Doira qanday cholg'u?", ["Zarbli", "Torli", "Puflama", "Elektron"], 0),
        ("Dutor nechta torli?", ["2", "4", "6", "8"], 0),
        ("Musiqa nima orqali ifodalanadi?", ["Tovushlar", "Faqat rasmlar", "Faqat sonlar", "Faqat yozuv"], 0)
    ],

    "Tasviriy san'at": [
        ("Asosiy ranglardan biri?", ["Qizil", "Jigarrang", "Kulrang", "Pushti"], 0),
        ("Rasm chizishda ishlatiladigan vosita?", ["Qalam", "Termometr", "Kompas", "Soat"], 0),
        ("Ranglar aralashmasi nima hosil qiladi?", ["Yangi rang", "Musiqa", "Son", "Matn"], 0),
        ("Portret nimani tasvirlaydi?", ["Insonni", "Tog'ni", "Daryoni", "Binoni"], 0),
        ("Manzara nima?", ["Tabiat tasviri", "Inson portreti", "Musiqa", "Matn"], 0)
    ],

    "Texnologiya": [
        ("Texnologiya darsida nima o'rganiladi?", ["Amaliy ishlar", "Faqat tarix", "Faqat she'r", "Faqat musiqa"], 0),
        ("Chizg'ich nima uchun kerak?", ["O'lchash", "Yozish", "Kesish", "Bo'yash"], 0),
        ("Tikuv mashinasi nima uchun ishlatiladi?", ["Tikish", "Chizish", "O'lchash", "Yuvish"], 0),
        ("Mehnat xavfsizligi nima?", ["Xavfsiz ishlash qoidalari", "O'yin", "Dam olish", "Sport"], 0),
        ("Qaychi nima uchun ishlatiladi?", ["Kesish", "O'lchash", "Yozish", "Chizish"], 0)
    ],

    "Jismoniy tarbiya": [
        ("Futbol jamoasida nechta o'yinchi bo'ladi?", ["11", "5", "6", "8"], 0),
        ("Basketbol savati qayerda bo'ladi?", ["Balandda", "Yerda", "Devorda", "Tomda"], 0),
        ("Yugurish qaysi sport turi?", ["Yengil atletika", "Shaxmat", "Suzish", "Kurash"], 0),
        ("Voleybol jamoasida maydonda nechta o'yinchi?", ["6", "5", "7", "11"], 0),
        ("Sport bilan shug'ullanish nimaga yordam beradi?", ["Sog'lom bo'lishga", "Charchashga", "Kasallikka", "Uyquga"], 0)
    ],

    "Chizmachilik": [
        ("Chizma nima uchun kerak?", ["Buyumni tasvirlash", "Qo'shiq aytish", "Hisoblash", "O'qish"], 0),
        ("Chizg'ich nima qiladi?", ["O'lchaydi", "Bo'yaydi", "Kesadi", "Yozadi"], 0),
        ("Masshtab nima?", ["Nisbat", "Rang", "Tovush", "Harakat"], 0),
        ("Aylana chizish asbobi?", ["Sirkul", "Chizg'ich", "Qaychi", "Transportir"], 0),
        ("Burchakni o'lchash asbobi?", ["Transportir", "Sirkul", "Qalam", "O'chirg'ich"], 0)
    ],

    "Astronomiya": [
        ("Quyosh nima?", ["Yulduz", "Sayyora", "Oy", "Kometa"], 0),
        ("Yer qaysi sayyora?", ["Uchinchi", "Birinchi", "Beshinchi", "Yettinchi"], 0),
        ("Yerning tabiiy yo'ldoshi?", ["Oy", "Mars", "Quyosh", "Venera"], 0),
        ("Quyosh tizimida nechta sayyora bor?", ["8", "7", "9", "10"], 0),
        ("Eng katta sayyora?", ["Yupiter", "Mars", "Yer", "Merkuriy"], 0)
    ],

    "Iqtisodiy bilim asoslari": [
        ("Pul nima uchun ishlatiladi?", ["Ayirboshlash va to'lov", "Faqat bezak", "O'yin", "Rasm"], 0),
        ("Daromad nima?", ["Olingan mablag'", "Xarajat", "Qarz", "Soliq"], 0),
        ("Byudjet nima?", ["Daromad va xarajat rejasi", "O'yin", "Kitob", "Sport"], 0),
        ("Tejamkorlik nima?", ["Mablag'ni oqilona ishlatish", "Isrof qilish", "Qarz olish", "Pul yo'qotish"], 0),
        ("Tovar nima?", ["Sotish uchun mahsulot", "Faqat xizmat", "Pul", "Qarz"], 0)
    ],

    "Tadbirkorlik asoslari": [
        ("Tadbirkor kim?", ["Biznes bilan shug'ullanuvchi", "Faqat o'quvchi", "Faqat sportchi", "Shifokor"], 0),
        ("Biznes reja nima?", ["Ish rejasi", "Ertak", "She'r", "Rasm"], 0),
        ("Mijoz kim?", ["Xaridor", "Sotuvchi", "Ishlab chiqaruvchi", "O'qituvchi"], 0),
        ("Reklama nima uchun kerak?", ["Mahsulotni tanitish", "Yashirish", "O'chirish", "Saqlash"], 0),
        ("Foyda nima?", ["Daromad va xarajat farqi", "Faqat xarajat", "Qarz", "Soliq"], 0)
    ],

    "Chaqiruvga qadar boshlang'ich tayyorgarlik": [
        ("Favqulodda vaziyatda nima qilish kerak?", ["Xavfsizlik qoidalariga amal qilish", "Vahimaga tushish", "Yashirinish", "Qoidalarni buzish"], 0),
        ("Birinchi yordam nima?", ["Shifokor kelguncha yordam", "Sport turi", "O'yin", "Dars"], 0),
        ("O'zbekiston davlat bayrog'i nechta rangdan iborat?", ["4", "2", "3", "5"], 0),
        ("Intizom nima?", ["Qoidalarga rioya qilish", "Tartibsizlik", "O'yin", "Dam olish"], 0),
        ("Jamoada ishlash nimani talab qiladi?", ["Hamkorlik", "Janjal", "Yolg'izlik", "Beparvolik"], 0)
    ]
}

# ==================================
# 3. FOYDALANUVCHILAR
# ==================================

users = {}

# ==================================
# 4. BOSHLASH
# ==================================

@bot.message_handler(commands=["start"])
def start(message):
    chat_id = message.chat.id

    users[chat_id] = {}

    markup = types.ReplyKeyboardMarkup(
        resize_keyboard=True
    )

    for i in range(5, 12):
        markup.add(f"{i}-sinf")

    bot.send_message(
        chat_id,
        "🏆 SHOX QUIZ BOT\n\n"
        "Assalomu alaykum!\n"
        "Bilimingizni sinab ko'ring!\n\n"
        "📚 Avval sinfingizni tanlang:",
        reply_markup=markup
    )

# ==================================
# 5. SINF TANLASH
# ==================================

@bot.message_handler(
    func=lambda m: m.text in [
        f"{i}-sinf" for i in range(5, 12)
    ]
)
def sinf_tanlash(message):
    chat_id = message.chat.id

    sinf = int(message.text.split("-")[0])

    users[chat_id] = {
        "sinf": sinf,
        "fan": None,
        "savollar": [],
        "index": 0,
        "ball": 0
    }

    markup = types.ReplyKeyboardMarkup(
        resize_keyboard=True
    )

    for fan in SINF_FANLARI[sinf]:
        markup.add(fan)

    bot.send_message(
        chat_id,
        f"✅ Siz {sinf}-sinfni tanladingiz!\n\n"
        "📖 Endi faningizni tanlang:",
        reply_markup=markup
    )

# ==================================
# 6. FAN TANLASH
# ==================================

@bot.message_handler(
    func=lambda m: any(
        m.text in fanlar for fanlar in SINF_FANLARI.values()
    )
)
def fan_tanlash(message):
    chat_id = message.chat.id

    if chat_id not in users or "sinf" not in users[chat_id]:
        bot.send_message(chat_id, "Avval /start bosing.")
        return

    fan = message.text

    if fan not in SINF_FANLARI[users[chat_id]["sinf"]]:
        bot.send_message(
            chat_id,
            "Bu fan siz tanlagan sinf uchun mavjud emas."
        )
        return

    if fan not in TESTLAR:
        bot.send_message(
            chat_id,
            "Bu fan uchun savollar hali qo'shilmagan."
        )
        return

    savollar = random.sample(
        TESTLAR[fan],
        min(5, len(TESTLAR[fan]))
    )

    users[chat_id]["fan"] = fan
    users[chat_id]["savollar"] = savollar
    users[chat_id]["index"] = 0
    users[chat_id]["ball"] = 0

    bot.send_message(
        chat_id,
        f"🚀 TEST BOSHLANDI!\n\n"
        f"🎓 Sinf: {users[chat_id]['sinf']}\n"
        f"📚 Fan: {fan}\n"
        f"❓ Savollar: {len(savollar)}",
        reply_markup=types.ReplyKeyboardRemove()
    )

    savol_yubor(chat_id)

# ==================================
# 7. SAVOL YUBORISH
# ==================================

def savol_yubor(chat_id):
    user = users[chat_id]
    index = user["index"]
    savollar = user["savollar"]

    if index >= len(savollar):
        natija_yubor(chat_id)
        return

    savol = savollar[index]

    markup = types.InlineKeyboardMarkup(
        row_width=2
    )

    for i, javob in enumerate(savol[1]):
        markup.add(
            types.InlineKeyboardButton(
                text=javob,
                callback_data=f"javob_{index}_{i}"
            )
        )

    bot.send_message(
        chat_id,
        f"❓ SAVOL {index + 1}/{len(savollar)}\n\n"
        f"{savol[0]}",
        reply_markup=markup
    )

# ==================================
# 8. JAVOBNI TEKSHIRISH
# ==================================

@bot.callback_query_handler(
    func=lambda call: call.data.startswith("javob_")
)
def javob_tekshirish(call):
    chat_id = call.message.chat.id

    if chat_id not in users:
        bot.answer_callback_query(
            call.id,
            "Avval /start bosing!"
        )
        return

    user = users[chat_id]

    try:
        _, index, javob = call.data.split("_")
        index = int(index)
        javob = int(javob)
    except ValueError:
        bot.answer_callback_query(call.id, "Xato!")
        return

    if index != user["index"]:
        bot.answer_callback_query(
            call.id,
            "Bu savolga allaqachon javob berilgan!"
        )
        return

    savol = user["savollar"][index]

    if javob == savol[2]:
        user["ball"] += 1
        bot.answer_callback_query(
            call.id,
            "✅ To'g'ri javob!"
        )
    else:
        bot.answer_callback_query(
            call.id,
            "❌ Noto'g'ri javob!"
        )

    bot.edit_message_reply_markup(
        chat_id,
        call.message.message_id,
        reply_markup=None
    )

    user["index"] += 1

    savol_yubor(chat_id)

# ==================================
# 9. NATIJA
# ==================================

def natija_yubor(chat_id):
    user = users[chat_id]

    jami = len(user["savollar"])
    ball = user["ball"]

    foiz = int(ball / jami * 100)

    if foiz >= 80:
        baho = "A'lo! 🏆"
    elif foiz >= 60:
        baho = "Yaxshi! 👍"
    elif foiz >= 40:
        baho = "Qoniqarli! 📚"
    else:
        baho = "Yana mashq qiling! 💪"

    markup = types.ReplyKeyboardMarkup(
        resize_keyboard=True
    )

    markup.add("🔄 Qayta test ishlash")
    markup.add("🏠 Bosh menyu")

    bot.send_message(
        chat_id,
        "🏆 TEST YAKUNLANDI!\n\n"
        f"🎓 Sinf: {user['sinf']}-sinf\n"
        f"📚 Fan: {user['fan']}\n"
        f"⭐ Ball: {ball}/{jami}\n"
        f"📊 Natija: {foiz}%\n\n"
        f"🎉 {baho}",
        reply_markup=markup
    )

# ==================================
# 10. QAYTA TEST
# ==================================

@bot.message_handler(
    func=lambda m: m.text == "🔄 Qayta test ishlash"
)
def qayta_test(message):
    chat_id = message.chat.id

    if chat_id not in users:
        start(message)
        return

    fan = users[chat_id]["fan"]

    if fan:
        savollar = TESTLAR[fan]

        users[chat_id]["savollar"] = random.sample(
            savollar,
            min(5, len(savollar))
        )

        users[chat_id]["index"] = 0
        users[chat_id]["ball"] = 0

        bot.send_message(
            chat_id,
            "🔄 Yangi test boshlandi!"
        )

        savol_yubor(chat_id)
    else:
        start(message)

# ==================================
# 11. BOSH MENYU
# ==================================

@bot.message_handler(
    func=lambda m: m.text == "🏠 Bosh menyu"
)
def bosh_menyu(message):
    start(message)

# ==================================
# 12. BOTNI ISHGA TUSHIRISH
# ==================================

print("SHOX QUIZ BOT ISHLAMOQDA!")

bot.infinity_polling()