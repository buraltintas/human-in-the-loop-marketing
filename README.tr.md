<p align="center"><a href="README.md">English</a> &nbsp;|&nbsp; <b>Türkçe</b></p>

# human-in-the-loop-marketing

Son sözü insanın söylediği bir yapay zekâ pazarlama çalışması (human-in-the-loop AI marketing). Claude Code için bir skill: dışarı çıkacak pazarlama yazısını araştırmadan onaya kadar hazırlar. Mail, LinkedIn mesajı, basın yazısı, açılış sayfası, sosyal medya gönderisi, mağaza metni.

Yazarlar yazar, jüri kimin yazdığını bilmeden puanlar ve eksiğini söyler. Jüri "bu gidebilir" diyene kadar metin yazarlara geri döner. Kazanan metin humanizer'dan geçer, sonra sana sunulur. Sen evet demeden hiçbir şey gitmez, yayınlanmaz.

```mermaid
flowchart TD
  P[İşi kendi cümlelerinle<br/>anlatırsın] --> A[Araştırma<br/>okur, firması, müşteri yorumları,<br/>ülke, ürün]
  A --> K{Dosya<br/>tamam mı?}
  K -->|hayır| A
  K -->|evet| B[Yazarlar<br/>birbirini görmez]
  B --> C[Jüri<br/>isimsiz puanlar, itiraz eder]
  C --> I{Jüri<br/>gitsin diyor mu?}
  I -->|hayır| H[Yazarlar<br/>itirazları cevaplar]
  H --> C
  H -->|bir bilgi ya da<br/>karar eksik| Q[Sana yalnız<br/>o sorulur]
  Q --> H
  I -->|evet| D[Humanizer<br/>ve bilgi kontrolü]
  D --> F{Sen okursun}
  F -->|değiştir, şunu ekle,<br/>bunu bir daha yazma| R[Sözün işin tarifine ve<br/>kurallara girer]
  F -->|şu skill'i kullan| S[Skill okunur, sana<br/>gösterilir, kurulur]
  R --> B
  S --> B
  F -->|evet| G[Gönderim ya da yayın]
  G -->|cevap gelir| B
```

## Neden yaptık

Kendi ürünümüzü üç ülkede tanıtmak için yüzden fazla firmaya mail hazırladık. İlk partiyi dört kez baştan yazdık, çünkü her seferinde bir adımı atlamıştık: kişiyi doğrulamak, ürünün o işi gerçekten yaptığına bakmak, metni bir başkasına okutmak.

Tek başına yazan yapay zekâ kendi metnini düzelttikçe daha dolambaçlı yazıyor. Son denememizde iki kısa mesajı 40 yazar baştan yazdı, başka 40 ajan puanladı. Tek ajanın önceden yazdığı metinler de isimsiz olarak aralarındaydı: biri 41 metin içinde sonuncu, öbürü 40 metin içinde 27. oldu.

Sonra işin sahibi, iki alıcının sitelerini ve müşteri yorumlarını okuyup okumadığımızı sordu. Yalnız profil başlıklarına bakmıştık. Kazanan metinlerden biri alıcının mesleğini yanlış söylüyor, öbürü yıllardır yaptığı işle ilgili acemi sorusu soruyordu. Jüri de fark etmemişti, çünkü ona da söylememiştik. O günden beri araştırma olmadan yazı yazılmıyor ve jüri okurun kim olduğunu biliyor.

## Ne yapar

1. Okur ve yol: sayfa ya da gönderiyse okurun kim olduğunu ve nereden geldiğini yazar. Mesajsa o ülkede izinsiz yazmanın yasal olup olmadığına bakar, sonra kişinin kendi sitesini, öbür firmalarını, müşterilerinin ne dediğini ve kendisinin ne anlattığını okur. Bundan kaynaklı kısa bir dosya çıkar; dosya yoksa yazarlar başlamaz. [`research.md`](plugins/human-in-the-loop-marketing/skills/marketing-copy/references/research.md)
2. Kanıt: bu meslek işini bugün nasıl yapıyor, hangi aracı kullanıyor, basın benzer araçlar hakkında ne yazmış.
3. Ürün: söz verilecek her şeyi koddan ya da canlı üründen kontrol eder.
4. Yazarlar ve jüri: farklı mesleklerden yazarlar aynı yazıyı birbirini görmeden yazar. Ayrı puanlayıcılar metinleri isimsiz puanlar. Bugün kullandığın metin de aralarına girer.
5. Düzeltme: her itiraz yazarlara geri gider, jüri yeni metni önceki kazananla yan yana puanlar. Jüri "bu gidebilir" diyene kadar böyle sürer. İtirazı kapanmamış metin onayına sunulmaz. Cevap yalnız senin bildiğin bir şeye bağlıysa sana o tek şey sorulur.
6. Humanizer: kazanan metindeki makine yazısı izlerini temizler.
7. Kontrol: yasak kelime, uzunluk ve tekrar taraması, iddiaların doğrulanması, metni ilk kez gören birinin tek okuması.
8. Onay: kime, hangi metin, hangi gün. Tek bir açık soru sorar ve cevabını bekler.
9. Senin cevabın: düzeltmen ya da isteğin kendi sözlerinle yazarlara geri gider, jüri yeni metni eskisiyle yan yana puanlar. "Bunu bir daha yazma" dersen kural olur ve bekleyen bütün metinler ona göre taranır. Hangi cevabın hangi adıma döndüğü [`human-approval.md`](plugins/human-in-the-loop-marketing/skills/marketing-copy/references/human-approval.md) içinde.
10. Yeni skill: istediğin anda bir skill söyleyebilirsin. Önce okunur, ne yaptığı ve neyi çalıştırdığı sana anlatılır, evet dersen yazarlar sonraki turda onu kullanır. [`adding-skills.md`](plugins/human-in-the-loop-marketing/skills/marketing-copy/references/adding-skills.md)
11. Gönderim ya da yayın: mesajlar az sayıda, tek tek gider. Geri dönen ya da spam sayılan mail olursa durur. Gelen mesaja verilecek cevap da tek satır olsa bile aynı yoldan geçer.

## Ne kullanır

| Parça | Ne işe yarıyor |
|---|---|
| [Claude Code](https://claude.com/claude-code) | Skill'i çalıştırır; yazarları ve jüriyi ayrı ajanlar olarak başlatır |
| [`write-and-score.js`](plugins/human-in-the-loop-marketing/skills/marketing-copy/workflows/write-and-score.js) | Yazma, puanlama, düzeltme ve yeniden puanlama turunu yöneten akış |
| [`check.py`](plugins/human-in-the-loop-marketing/skills/marketing-copy/scripts/check.py) | Yasak kelime, uzunluk, tekrar ve eksik alan taraması. Yalnız Python 3 ister |
| [humanizer](https://github.com/blader/humanizer) (Siqi Chen, MIT) | Metindeki yapay zekâ izlerini bulur. Ayrıca kurulur |
| [marketingskills](https://github.com/coreyhaines31/marketingskills) (Corey Haines, MIT) | Yazarların okuduğu pazarlama bilgisi: cold-email, copywriting, customer-research, offers. İsteğe bağlı, ayrıca kurulur |

Yazım kuralları [`writing-rules.md`](plugins/human-in-the-loop-marketing/skills/marketing-copy/references/writing-rules.md), ülke kuralları [`countries.md`](plugins/human-in-the-loop-marketing/skills/marketing-copy/references/countries.md) içinde. İngiltere, ABD, Almanya, Birleşik Arap Emirlikleri ve Türkiye var.

## Ülke eklemek

Rehber [`adding-a-country.md`](plugins/human-in-the-loop-marketing/skills/marketing-copy/references/adding-a-country.md) içinde (İngilizce): izinsiz neyin gönderilebileceğine dair yedi soru, cevapların nerede aranacağı, o mesleğin orada nasıl konuştuğu, ürünün orada çalışıp çalışmadığı ve sonunda neyin yazılacağı. Örnek olarak Birleşik Arap Emirlikleri baştan sona işlenmiş durumda. Ülke paylaşmak istersen satırı, resmî linkleri ve okuduğun tarihi içeren bir pull request aç.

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
- Büyük tur kullanım hakkı harcar. 40 yazar ve 40 puanlayıcılık tur yaklaşık 5,5 milyon token işledi. Akış varsayılan olarak 10 yazarla başlar; jüri en çok dört kez oturur.
- Ülke notları hukuki görüş değildir. Her partiden önce resmî sayfayı yeniden aç.
- Şimdiye kadar en çok mail ve LinkedIn mesajında kullandık. Sayfa, gönderi ve mağaza metni aynı adımlardan geçer ama onlarda daha az denendi.
- Toplu mail aracı değildir. Her mesaj bir kişiye yazılır.

## Lisans

[MIT](LICENSE)
