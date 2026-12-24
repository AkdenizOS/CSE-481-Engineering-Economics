# Lab

[akdenizos.org/lab/cse-481](https://akdenizos.org/lab/cse-481/) bu klasörü ve menünün gösterdiği dosyaları doğrudan `main` dalından okur, kopyasını tutmaz. Burada yapılan bir düzeltme, birkaç dakika içinde sitede görünür.

| Dosya | Ne işe yarar |
|-------|--------------|
| `menu.json` | Dersin menüsü: bölümler ve altlarındaki sayfalar |
| `<konu>.html` | Etkileşimli bir ders |
| `arama.json` | Aramanın okuduğu dizin; `python3 lab/dizin.py` üretir, elle değiştirme |

## Katkı

- **Hata mı gördün, eksik mi var?** Labdaki her sayfada "Katkıda bulun" butonu var; bu repoda bir issue açar. GitHub hesabı yeterli.
- **Kendin düzelteceksen** dosyayı GitHub'da kalem simgesiyle aç, değiştir, pull request gönder.

## Menüye sayfa eklemek

`menu.json` içindeki `parts` listesi menüdeki akordiyonlardır. Her `items` satırı şunlardan biridir:

```json
{ "slug": "konu", "title": "Etkileşimli ders", "lecture": "W1", "min": 45, "desc": "..." }
{ "title": "Bir not", "file": "weeks/01-konu.md" }
{ "title": "Bir PDF", "file": "exams/2025-final.pdf" }
```

- `slug`: bu klasördeki `<slug>.html` dersi. Dosyada sırayla `<style>`, `<header class="lesson-head">`, `<article class="lesson">` ve `<script>` bulunur; kurallar [lab kılavuzunda](https://github.com/AkdenizOS/AkdenizOS.github.io/blob/main/lab/README.md#writing-a-lesson). `slug` değişirse öğrencilerin o dersteki ilerlemesi kaybolur.
- `file`: `.md` dosyaları labda sayfa olarak, diğerleri GitHub'da açılır.

İçerik değiştikten sonra `python3 lab/dizin.py` çalıştırılırsa arama da yeni metni bulur.
