<p align="center"><b>Türkçe</b> &nbsp;|&nbsp; <a href="README.en.md">English</a></p>

# outreach-mail-kit

Son sözü insanın söylediği bir yapay zekâ pazarlama çalışması (human-in-the-loop AI marketing). Claude Code için bir skill: tanımadığın bir firmaya gidecek ilk maili, LinkedIn mesajını ya da basın yazısını araştırmadan gönderim takvimine kadar hazırlar.

Yazarlar yazar, jüri kimin yazdığını bilmeden puanlar, kazanan metin humanizer'dan geçer, sonra sana sunulur. Sen evet demeden hiçbir şey gitmez.

```mermaid
flowchart LR
  A[Kişi ve kanıt] --> B[Yazarlar<br/>birbirini görmez]
  B --> C[Jüri<br/>isimsiz puanlar]
  C -->|sınırın altında| B
  C --> D[Humanizer]
  D --> E[Doğruluk kontrolü]
  E --> F{İnsan onayı}
  F -->|hayır| B
  F -->|evet| G[Takvim]
```

## Neden yaptık

Kendi ürünümüzü üç ülkede tanıtmak için yüzden fazla firmaya mail hazırladık. İlk partiyi dört kez baştan yazdık, çünkü her seferinde bir adımı atlamıştık: kişiyi doğrulamak, ürünün o işi gerçekten yaptığına bakmak, metni bir başkasına okutmak.

Tek başına yazan yapay zekâ kendi metnini düzelttikçe daha dolambaçlı yazıyor. Son denememizde iki kısa mesajı 40 yazar baştan yazdı, başka 40 ajan puanladı. Tek ajanın önceden yazdığı metinler de isimsiz olarak aralarındaydı: biri 41 metin içinde sonuncu, öbürü 40 metin içinde 27. oldu.

## Ne yapar

1. Yol ve kişi: o ülkede izinsiz yazmanın yasal olup olmadığına bakar, kişiyi ve görevini firmanın kendi sitesinden doğrular.
2. Kanıt: bu meslek işini bugün nasıl yapıyor, hangi aracı kullanıyor, basın benzer araçlar hakkında ne yazmış.
3. Ürün: söz verilecek her şeyi koddan ya da canlı üründen kontrol eder.
4. Yazarlar ve jüri: farklı mesleklerden yazarlar aynı mesajı birbirini görmeden yazar. Ayrı puanlayıcılar metinleri isimsiz puanlar. Bugün kullandığın metin de aralarına girer.
5. Humanizer: kazanan metindeki makine yazısı izlerini temizler.
6. Kontrol: yasak kelime, uzunluk ve tekrar taraması, iddiaların doğrulanması, metni ilk kez gören birinin tek okuması.
7. Onay: kime, hangi metin, hangi gün. Tek bir açık soru sorar ve cevabını bekler.
8. Takvim ve sonrası: az sayıda, tek tek gönderim. Geri dönen ya da spam sayılan mail olursa durur.

## Ne kullanır

| Parça | Ne işe yarıyor |
|---|---|
| [Claude Code](https://claude.com/claude-code) | Skill'i çalıştırır; yazarları ve jüriyi ayrı ajanlar olarak başlatır |
| [`write-and-score.js`](plugins/outreach-mail-kit/skills/outreach-mail/workflows/write-and-score.js) | Yazar ve jüri turunu yöneten akış |
| [`check.py`](plugins/outreach-mail-kit/skills/outreach-mail/scripts/check.py) | Yasak kelime, uzunluk, tekrar ve eksik alan taraması. Yalnız Python 3 ister |
| [humanizer](https://github.com/blader/humanizer) (Siqi Chen, MIT) | Metindeki yapay zekâ izlerini bulur. Ayrıca kurulur |
| [marketingskills](https://github.com/coreyhaines31/marketingskills) (Corey Haines, MIT) | Yazarların okuduğu pazarlama bilgisi: cold-email, copywriting, customer-research, offers. İsteğe bağlı, ayrıca kurulur |

Yazım kuralları [`writing-rules.md`](plugins/outreach-mail-kit/skills/outreach-mail/references/writing-rules.md), ülke kuralları [`countries.md`](plugins/outreach-mail-kit/skills/outreach-mail/references/countries.md) içinde. İngiltere, ABD, Almanya ve Türkiye var.

## Kurulum

Claude Code içinde:

```
/plugin marketplace add buraltintas/outreach-mail-kit
/plugin install outreach-mail-kit@outreach-mail-kit
```

Humanizer için:

```
/plugin marketplace add blader/humanizer
/plugin install humanizer@humanizer
```

Sonra projende düz yazıyla iste: "Leeds'teki emlak ofislerine yazmak istiyorum, kime ne yazalım?" İlk işi ürününü anlatan bir `product.md` istemek olur; yoksa birlikte yazarsınız.

## Bilmen gerekenler

- Puan, yapay zekâ okurlarının görüşüdür, cevap oranı değildir. Aynı jüri aynı metinleri bir sonraki turda ters sırayla dizebildi. Anlaşılmayan cümleyi bulmakta iyi, hangisine daha çok cevap geleceğini bilmekte güvenilmez.
- Bizim gönderimlerimizin cevap oranı henüz belli değil. Bu yüzden burada bir başarı rakamı yok.
- Büyük tur kullanım hakkı harcar. 40 yazar ve 40 puanlayıcılık tur yaklaşık 5,5 milyon token işledi. Akış varsayılan olarak 10 yazarla başlar.
- Ülke notları hukuki görüş değildir. Her partiden önce resmî sayfayı yeniden aç.
- Toplu mail aracı değildir. Her mesaj bir kişiye yazılır.

## Lisans

[MIT](LICENSE)
