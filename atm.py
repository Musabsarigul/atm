
kullanıcılar={} 
paramiktarı={}
while True:
    sorgu=input(str("Merhaba High Run atmesine hoş geldiniz \n Hihg Run hesabınız varmı?(var/yok/çık) "))
    print(sorgu)
    if sorgu==("var"):
        ad=input(str("lütfen adını gir "))
        sifre=input("Lütfen şifreyi gir ")
        if ad in kullanıcılar and kullanıcılar[ad]==sifre:
            print("hoş geldin ")
            seçim=int(input("Neden buradasın??\n1) Para yatırma\n2)Para çekme "))
            if ad not in paramiktarı:
             paramiktarı[ad]=0
            if seçim==(1):
                print("Mevcut bakiyen",paramiktarı[ad])
                ekle=int(input("Kaç tl yüklemek istersin? "))
                paramiktarı[ad]+=ekle
                print("Mevcut bakiyen",paramiktarı[ad])
            if seçim==(2):
               print("Hesaptaki mevcut miktar",paramiktarı[ad])
               çıkar=int(input("Kaç tl para çekmek istersin? "))
               paramiktarı[ad]-=çıkar
               print("Hesaptaki mevcut miktar",paramiktarı[ad])
        else:
            print("Tekrar deneyin ")
    elif sorgu==("yok"):
        yeniad=str(input("Lütfen yeni kullanıcı adı belirle "))
        yenişifre=str(input("Lütfen yeni şifre belirle  "))
        if yeniad in kullanıcılar:
            print("Zaten boyle bir hesap var")
        else:
            kullanıcılar[yeniad]=yenişifre
            print("Yeni kulanıcı eklendi")
    elif sorgu==("çık"):
     print("Tekrar görüsmek üzere")
     break
    else:
       print("Lütfen sadece (var/yok/çık) seceneklerini kullanın ") 

        