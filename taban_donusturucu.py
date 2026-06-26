#ELANUR USŞEN 

print("                     🌸 ----TABAN DEGISTIRME UYGULAMASINA HOSGELDINIZ----🌸")
secim = 4
sayac = 0
while secim != 3:
    print("\n     1-->2'LİK TABANDAN 10'LUK TABANA CEVİRME\n     2-->10'LUK TABANDAN 2'LİK TABANA CEVİRME\n     3-->CIKIS")
    secim = int(input("\n🌸>LUTFEN YUKARIDAKI SECENEKLERDEN ISTEDIGINIZ BIR TANESINI SECEREK ISLEMINIZE DEVAM EDINIZ:"))
    if secim == 3:
        print("🌸>CIKIS ISLEMINIZ BASARIYLA GERCEKLESMISTIR!")
    elif secim == 1:
        print("🌸>2'LİK TABANDAN 10'LUK TABANA CEVİRME SECENEGINI SECTINIZ-->IŞLEM BASLIYOR...")
        while True:
            sayi= (input("\n🌸>LUTFEN 2'LIK TABANDA OLAN BIR SAYI GIRINIZ:"))
            kontrol = 0
            for i in sayi:
                if i not in "10":
                    kontrol = 1
                if kontrol == 1:
                    print("\n✨>UYARI:UZGUNUM HATALI GIRISTE BULUNDUNUZ LUTFEN TEKRAR DENEYINIZ :(")
                    break
            else:
              print("\n🌸>DOGRU SAYI GIRISI YAPILDI-->ISLEMINIZ BASLAMISTIR...")
              sayi1=sayi[::-1]
              toplam=0
              us=0
              for i in sayi1:
                  i=int(i)
                  toplam+=i*2**us
                  us+=1
              print(f"\nSONUC:\n{sayi} SAYİISININ 10 TABANINDAKI VERSIYONU: {toplam}\n")
              break

    elif secim == 2:
        print("🌈10'LUK TABANDAN 2'LİK TABANA CEVİRME SECENEGINI SECTINIZ-->ISLEM BASLIYOR...")
        sayi = int(input("\n🌈LUTFEN 10'LUK TABANDA OLAN BIR SAYI GIRINIZ:"))
        s = sayi
        ikilik_sayi = ""
        while sayi != 0:
            kalan = sayi % 2
            sayi = (sayi - kalan) // 2
            ikilik_sayi += str(kalan)
        ikilik_sayi = ikilik_sayi[::-1]
        print(f"\nSONUC:\n{s} SAYISININ IKILIK SISTEMDEKI HALI: {ikilik_sayi}\n")

    else:
     print("✨>HATALI TUSLAMA YAPTINIZ LUTFEN TEKRAR DENEYINIZ!")
print("\n✨>PROGRAM SONA ERMISTIR...")



