# pomodoro-cli

Terminalde çalışan, istatistik tutan sade bir Pomodoro zamanlayıcısı.

Pomodoro tekniği: 25 dakika odaklan, 5 dakika mola ver, her 4 turda bir uzun mola.
Hiçbir dış bağımlılığı yoktur, sadece Python 3.9+ yeterlidir.

## Kurulum

```bash
git clone https://github.com/CumaDogangithub/pomodoro-cli.git
cd pomodoro-cli
pip install -e .
```

Kurmadan da çalıştırabilirsin: `python -m pomodoro ...`

## Kullanım

```bash
pomodoro start                      # 4 tur, 25/5/15 dakika
pomodoro start -r 6 -w 50 -s 10     # 6 tur, 50 dk çalışma, 10 dk mola
pomodoro start -t ders              # oturumu "ders" etiketiyle kaydet
pomodoro start -q                   # bildirim gönderme
pomodoro stats                      # bugün, bu hafta, toplam, seri
pomodoro history -n 20              # son 20 çalışma oturumu
```

`Ctrl+C` ile turu yarıda kesebilirsin; yarım kalan tur da "yarım" olarak kaydedilir.

## Örnek çıktı

```
Odak      12:34 [##############----------------]
```

```
Bugün      : 3 pomodoro (75 dk)
Bu hafta   : 11 pomodoro (275 dk)
Toplam     : 42 pomodoro
Seri       : 5 gün
Etiketler  :
  ders            7
  proje           4
```

## Veriler nerede?

Geçmiş `~/.pomodoro/history.json` dosyasında tutulur.
Farklı bir klasör için `POMODORO_HOME` ortam değişkenini ayarlayabilirsin.

## Testler

```bash
python -m unittest
```
