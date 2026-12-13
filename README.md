<div align="center">

<img src="assets/logo.png" width="96" alt="GoodByeDPI Tray">

# GoodByeDPI Tray

**[GoodbyeDPI](https://github.com/ValdikSS/GoodbyeDPI)'yi sistem tepsisinden tek tıkla yönetin.**

[![Release](https://img.shields.io/github/v/release/Gozuken/GoodByeDpiTray?style=flat-square)](../../releases/latest)
[![Downloads](https://img.shields.io/github/downloads/Gozuken/GoodByeDpiTray/total?style=flat-square)](../../releases)
[![Windows](https://img.shields.io/badge/Windows-10%20%7C%2011-0078D4?style=flat-square&logo=windows)](#)
[![License](https://img.shields.io/github/license/Gozuken/GoodByeDpiTray?style=flat-square)](LICENSE)

[**⬇ İndir**](../../releases/latest)

</div>

---

| | |
|:-:|---|
| <img src="assets/on.png" width="32"> | **Çalışıyor** — GoodbyeDPI aktif |
| <img src="assets/off.png" width="32"> | **Durdu** — GoodbyeDPI kapalı |

## ✨ Özellikler

- 🚀 Açılışta otomatik başlar, konsol penceresi açılmaz
- 🔀 Sağ tık menüsünden mod değiştirme (TTL 3/5/7, Auto TTL, `-5` `-6` `-7` `-9`, DNS yönlendirmeli)
- ⏯️ Başlat / Durdur / Yeniden Başlat
- 🔔 GoodbyeDPI beklenmedik şekilde kapanırsa bildirim
- 📦 Her şey tek zip'te: GoodbyeDPI ve WinDivert dahil

## 🚀 Kurulum

1. [Releases](../../releases/latest) sayfasından `GoodbyeDPI-Tray.zip` dosyasını indirin
2. Bir klasöre çıkarın
3. `goodbyedpiTray.exe`'yi çalıştırın (yönetici izni ister)

Hepsi bu. Kapatmak için tepsi simgesine sağ tıklayıp **Çıkış**'ı seçin.

> [!NOTE]
> WinDivert bir paket yakalama sürücüsü olduğu için Windows Defender ve bazı antivirüsler GoodbyeDPI'yi "HackTool" olarak işaretleyebilir. Bu bir yanlış alarmdır.

<details>
<summary><b>🛠️ Kaynaktan çalıştırma</b></summary>

<br>

```bash
pip install -r requirements.txt
```

[GoodbyeDPI release zip'indeki](https://github.com/ValdikSS/GoodbyeDPI/releases) `x86_64` klasöründen `goodbyedpi.exe`, `WinDivert.dll` ve `WinDivert64.sys` dosyalarını `dpitray.py` ile aynı klasöre koyun, ardından **yönetici olarak açılmış** bir terminalde:

```bash
python dpitray.py
```

Exe oluşturmak için:

```bash
pip install pyinstaller
pyinstaller goodbyedpiTray.spec
```

</details>

<details>
<summary><b>📦 Release çıkarma</b></summary>

<br>

`v` ile başlayan bir tag push'landığında GitHub Actions exe'yi derler, GoodbyeDPI'yi indirip SHA256 ile doğrular ve hepsini `GoodbyeDPI-Tray.zip` olarak Release'e ekler:

```bash
git tag v1.0.1
git push origin v1.0.1
```

</details>

## 📄 Lisans

[MIT](LICENSE). Paketlenen GoodbyeDPI (Apache-2.0) ve WinDivert (LGPLv3) kendi lisanslarına tabidir; lisans metinleri release zip'indeki `licenses/` klasöründedir.
