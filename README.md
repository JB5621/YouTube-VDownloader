# YouTube Video Downloader (Türkmen Tili)

`yt-dlp` ulanylyan güýçli YouTube wideo ýüklemegi, hil saýlamagynyň mümkinçiligi bilen.

## Aýratmentleri

✨ **Wideo Ýükleme**
- Wiçel hil-satynyňda wideolary ýükläň (Best, 1080p, 720p, 480p, 360p)
- Audio-ny MP3 hökmünde gözele bitrate bilen ýükläň (320kbps, 256kbps, 192kbps, 128kbps)
- Faýldan köp wideolary toplumy ýükläň
- Hakyky wagt ýükleme progress görkezmesi

## Gurnamak

### Talap edilýän zatlary
- Python 3.7+
- Git

### Sazlamak

1. Repozitoriany klonlaň:
```bash
git clone https://github.com/yourusername/youtube-downloader.git
cd youtube-downloader
```

2. Wirtulalynyň gurnagy döre:
```bash
python -m venv venv
.\venv\Scripts\activate
```

3. Alyşdyrylýan zatlary gurnaň:
```bash
pip install yt-dlp ffmpeg-python
```

## Ulanylşy

Programany ýürtüň:
```bash
python ytdlp.py
```

### Menu Saýlawlary

1. **Wideo ýükleme** - Bir YouTube wideosyny ýükläň
2. **Audio-ny diňe MP3 hökmünde ýükläň** - Audioy MP3 hökmünde ýüze alyň
3. **Faýldan toplumy ýükläň** - Faýldan köp wideolary ýükläň
4. **Wideo hili sazlaň** - Wideo rezolýusiýasyny saýlaň
5. **Audio hili sazlaň** - Audio bitrate-ini saýlaň
6. **Häzirki sazlamaky gözläň** - Işjeň hil sazlamalaryny barlaň
7. **Çyk** - Programany ýapaň

### Mysaly

```
Saýlawyny seçiň (1-7): 1
YouTube URL-ini giriziň: https://www.youtube.com/watch?v=dQw4w9WgXcQ
```

Wideolar `downloads` papkasyna ýüklenir.

## Hil Saýlawlary

### Wideo Hilleri
- **Best (4K+)** - Iň ýokary çykkyn hili
- **1080p** - Doly HD
- **720p** - HD
- **480p** - Standart kesilişi
- **360p** - Käbillik kemçiligiň üçin

### Audio Hilli (MP3)
- **Best (320kbps)** - Iň ýokary hili
- **High (256kbps)** - Ýokary hili
- **Medium (192kbps)** - Standart hili (bellilenen)
- **Low (128kbps)** - Käbillik kemçiligiň üçin

## Faýl Gurluşy

```
youtube-downloader/
├── ytdlp.py          # Esasy programma
├── README.md         # Bu faýl
├── venv/             # Wirtulalynyň gurnagy
└── downloads/        # Ýüklenen faýllar (awtomatiki döredilen)
```

## Talap edilýän zatlary

- `yt-dlp` - YouTube ýüklemegiň programasy
- `ffmpeg-python` - Audio konwersiýasy üçin FFmpeg wrapper
- `future` - Python 2/3 birleşdiriş kitaplary

## Bellikler

- Ýüklemek üçin internet baglanyşygynyň bardygyny göz öňünde tutuň
- Köp faýllar siziň baglanyşygynyzyň tizligine bagly bolup wagt talap edip bilär
- Ýüklenen faýllar `downloads` papkasyna ýüklenir
- YouTube-nyň Hyzmat Şertlerini abraýlaň

## Litsenziya

MIT Litsenziyasy

## Autor

yt-dlp ulanylyan ❤️ bilen döredildi
