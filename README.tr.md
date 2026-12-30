<p align="center"><a href="README.md">English</a> &nbsp;|&nbsp; <b>Türkçe</b></p>

# human-in-the-loop-marketing

Son sözü insanın söylediği bir yapay zekâ pazarlama çalışması (human-in-the-loop AI marketing). Claude Code için bir skill: dışarı çıkacak pazarlama yazısını araştırmadan onaya kadar hazırlar. Mail, LinkedIn mesajı, basın yazısı, açılış sayfası, sosyal medya gönderisi, mağaza metni.

Yazarlar yazar, jüri kimin yazdığını bilmeden puanlar ve eksiğini söyler. Metin o eksiklere göre düzeltilip yeniden puanlanır. Kazanan metin humanizer'dan geçer, sonra sana sunulur. Sen evet demeden hiçbir şey gitmez, yayınlanmaz.

```mermaid
flowchart TD
  A[Okur ve kanıt] --> B[Yazarlar<br/>birbirini görmez]
  B --> C[Jüri<br/>isimsiz puanlar]
  C --> H[Düzeltme<br/>jürinin itirazlarına göre]
  H --> I[Jüri<br/>yeniden puanlar]
  I -->|sınırın altında| B
  I --> D[Humanizer]
  D --> E[Doğruluk kontrolü]
  E --> F{İnsan onayı}
  F -->|hayır| B
  F -->|evet| G[Gönderim ya da yayın]
```

## Neden yaptık

Kendi ürünümüzü üç ülkede tanıtmak için yüzden fazla firmaya mail hazırladık. İlk partiyi dört kez baştan yazdık, çünkü her seferinde bir adımı atlamıştık: kişiyi doğrulamak, ürünün o işi gerçekten yaptığına bakmak, metni bir başkasına okutmak.

Tek başına yazan yapay zekâ kendi metnini düzelttikçe daha dolambaçlı yazıyor. Son denememizde iki kısa mesajı 40 yazar baştan yazdı, başka 40 ajan puanladı. Tek ajanın önceden yazdığı metinler de isimsiz olarak aralarındaydı: biri 41 metin içinde sonuncu, öbürü 40 metin içinde 27. oldu.

## Ne yapar

1. Okur ve yol: sayfa ya da gönderiyse okurun kim olduğunu ve nereden geldiğini yazar. Mesajsa o ülkede izinsiz yazmanın yasal olup olmadığına bakar, kişiyi ve görevini firmanın kendi sitesinden doğrular.
2. Kanıt: bu meslek işini bugün nasıl yapıyor, hangi aracı kullanıyor, basın benzer araçlar hakkında ne yazmış.
3. Ürün: söz verilecek her şeyi koddan ya da canlı üründen kontrol eder.
4. Yazarlar ve jüri: farklı mesleklerden yazarlar aynı yazıyı birbirini görmeden yazar. Ayrı puanlayıcılar metinleri isimsiz puanlar. Bugün kullandığın metin de aralarına girer.
5. Düzeltme: jürinin "eksik" dedikleri yazarlara geri gider. Düzelen metin, önceki kazananla yan yana yeniden puanlanır. Cevaplanamayan itiraz sana açıkça söylenir.
6. Humanizer: kazanan metindeki makine yazısı izlerini temizler.
7. Kontrol: yasak kelime, uzunluk ve tekrar taraması, iddiaların doğrulanması, metni ilk kez gören birinin tek okuması.
8. Onay: kime, hangi metin, hangi gün. Tek bir açık soru sorar ve cevabını bekler.
9. Gönderim ya da yayın: mesajlar az sayıda, tek tek gider. Geri dönen ya da spam sayılan mail olursa durur.

## Ne kullanır

| Parça | Ne işe yarıyor |
|---|---|
| [Claude Code](https://claude.com/claude-code) | Skill'i çalıştırır; yazarları ve jüriyi ayrı ajanlar olarak başlatır |
| [`write-and-score.js`](plugins/human-in-the-loop-marketing/skills/marketing-copy/workflows/write-and-score.js) | Yazma, puanlama, düzeltme ve yeniden puanlama turunu yöneten akış |
| [`check.py`](plugins/human-in-the-loop-marketing/skills/marketing-copy/scripts/check.py) | Yasak kelime, uzunluk, tekrar ve eksik alan taraması. Yalnız Python 3 ister |
| [humanizer](https://github.com/blader/humanizer) (Siqi Chen, MIT) | Metindeki yapay zekâ izlerini bulur. Ayrıca kurulur |
| [marketingskills](https://github.com/coreyhaines31/marketingskills) (Corey Haines, MIT) | Yazarların okuduğu pazarlama bilgisi: cold-email, copywriting, customer-research, offers. İsteğe bağlı, ayrıca kurulur |

Yazım kuralları [`writing-rules.md`](plugins/human-in-the-loop-marketing/skills/marketing-copy/references/writing-rules.md), ülke kuralları [`countries.md`](plugins/human-in-the-loop-marketing/skills/marketing-copy/references/countries.md) içinde. İngiltere, ABD, Almanya ve Türkiye var.

## Kurulum

Claude Code içinde:

```
/plugin marketplace add buraltintas/human-in-the-loop-marketing
/plugin install human-in-the-loop-marketing@human-in-the-loop-marketing
```

Humanizer için:

```
/plugin marketplace add blader/humanizer
/plugin install humanizer@humanizer
```

Sonra projende düz yazıyla iste: "Leeds'teki emlak ofislerine yazmak istiyorum, kime ne yazalım?" İlk işi ürününü anlatan bir `product.md` istemek olur; yoksa birlikte yazarsınız.

## Bilmen gerekenler

- Puan, yapay zekâ okurlarının görüşüdür, cevap ya da tıklama oranı değildir. Aynı jüri aynı metinleri bir sonraki turda ters sırayla dizebildi. Anlaşılmayan cümleyi bulmakta iyi, hangisine daha çok cevap geleceğini bilmekte güvenilmez.
- Bizim gönderimlerimizin cevap oranı henüz belli değil. Bu yüzden burada bir başarı rakamı yok.
- Büyük tur kullanım hakkı harcar. 40 yazar ve 40 puanlayıcılık tur yaklaşık 5,5 milyon token işledi. Akış varsayılan olarak 10 yazarla başlar; jüri iki kez oturur.
- Ülke notları hukuki görüş değildir. Her partiden önce resmî sayfayı yeniden aç.
- Şimdiye kadar en çok mail ve LinkedIn mesajında kullandık. Sayfa, gönderi ve mağaza metni aynı adımlardan geçer ama onlarda daha az denendi.
- Toplu mail aracı değildir. Her mesaj bir kişiye yazılır.

## Lisans

[MIT](LICENSE)
