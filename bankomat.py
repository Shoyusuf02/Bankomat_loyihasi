import json


def r_bank():
    with open('bank.json',"r") as f:
        try:
            data=json.load(f)
            return dict(data)
        except:
            print("fayl bo'sh")
            return False

def w_bank(data):
    with open('bank.json','w') as f:
        json.dump(data,f,indent=4)

data=r_bank()
if not data:
    print("karta malumotlari mavjud emas")
    exit()
karta=input('karta raqamingiz>>')
def kartani_tekshirish():
    if karta in data:
        count=0
        while count<3:
            kod=input("parolni kirint>>")
            if kod==data[karta]["parol"]:
                return True
            else:
                count+=1
                print("parol noto'g'ri")
        data[karta]['blok']=True
        w_bank(data)
        print('karta bloklandi')
        return False
    else:
        print('bunday karta mavjud emas')
        return

def balansni_korish():
    print(data[karta]['balans'])

def balansni_ozgartirish():
    print("pul qo'shish uchun 1")
    print("pul yechish uchun 2")
    tanlov=input(">>")
    if tanlov=="1":
        summa=int(input("qo'shiladigan summa"))
        data[karta]['balans']+=summa
        print("pul qo'shildi",data[karta]['balans'])
    elif tanlov=="2":
        summa=int(input("yechiladigan summa"))
        summa1=summa*0.01
        umumiy=summa+summa1
        print(umumiy)
        if umumiy<=data[karta]['balans']:
            data[karta]['balans']-=umumiy
            print("pul yechildi\nyangi balans",data[karta]['balans'])
        else:
            print("balans yetarli emas")
    else:
        print("noto'g'ri tanlov")
    w_bank(data)

def parolni_ozgartirish():
    eski=input("eski parolni kiriting")
    if eski==data[karta]['parol']:
        yangi=input("yangi parol>>")
        data[karta]['parol']=yangi
        w_bank(data)
        print("parol muvofaqqiyatli o'zgartirildi")
    else:
        print("eski parol xato")

def sms_habarnoma():
    print("sms habarnoma yoqish uchun 1")
    print("sms habarnoma o'chirish uchun...")
    tanlov=input("tanlovingiz (1 vs ... )>>")
    if tanlov=="1":
        raqam=input("tel raqam>>")
        data[karta]['sms']=raqam
        w_bank(data)
        print("sms habarnoma",data[karta]['sms'],"raqamga yoqildi")
    else:
        data[karta]["sms"]=None
        print("sms habarnoma o'chirildi")
        w_bank(data)

def meneger():
    if not kartani_tekshirish():
        return
    while True:
        print(">> Menyu <<")
        kod=input("1.balansni ko'rish\n2.balansga qo'shish va chiqarish\n3.sms habarnoma yoqish va o'chirish\n4.parolni o'zgartirish\n5.chiqish\ntanlovingiz>>")
        if kod=="1":
            balansni_korish()
        elif kod=="2":
            balansni_ozgartirish()
        elif kod=="3":
            sms_habarnoma()
        elif kod=="4":
            parolni_ozgartirish()
        else:
            break

meneger()