# GoodByeDPI Tray

GoodbyeDPI'yi sistem tepsi alanında (system tray) çalıştırarak arka planda yönetmenizi sağlayan basit bir Windows uygulaması.

## Özellikler

- GoodbyeDPI'yi otomatik olarak arka planda başlatır (varsayılan: TTL 3)
- Sistem tepsisinde simge olarak gösterilir, durum (çalışıyor/durdu) ipucunda görünür
- **Mod Seçimi:** Sağ tık menüsünden farklı GoodbyeDPI modları arasında geçiş yapabilirsiniz (TTL 3/5/7, Auto TTL, `-5`/`-6`/`-7`/`-9` modları, DNS yönlendirmeli mod)
- **Başlat / Durdur / Yeniden Başlat** kontrolleri sağ tık menüsünden yapılabilir
- GoodbyeDPI beklenmedik şekilde kapanırsa bildirim gösterir
- Tek instance kontrolü (çift çalışmayı engeller)
- Konsol penceresi açılmaz

## Kurulum (önerilen)

1. [Releases](../../releases) sayfasından son `GoodbyeDPI-Tray.zip` dosyasını indirin
2. Zip'i bir klasöre çıkarın
3. `goodbyedpiTray.exe` dosyasını çalıştırın (yönetici izni ister)
4. Sağ tık menüsünden "Çıkış" ile kapatabilirsiniz

Zip, [GoodbyeDPI](https://github.com/ValdikSS/GoodbyeDPI) 0.2.3rc3'ün gerekli dosyalarını (`goodbyedpi.exe`, `WinDivert.dll`, `WinDivert64.sys`) ve lisanslarını içerir; ayrıca bir şey indirmenize gerek yoktur.

> **Antivirüs uyarısı:** WinDivert bir ağ paketi yakalama sürücüsü olduğu için Windows Defender ve bazı antivirüsler GoodbyeDPI'yi "HackTool" olarak işaretleyebilir. İmzasız PyInstaller exe'leri de zaman zaman yanlış alarm verir.

## Gereksinimler

- Windows 10/11 (64-bit)
- Yönetici yetkisi (WinDivert sürücüsünü yüklemek için)

## Kaynaktan çalıştırma

```bash
pip install -r requirements.txt
```

[GoodbyeDPI release zip'ini](https://github.com/ValdikSS/GoodbyeDPI/releases) indirin ve `x86_64` klasöründeki **üç dosyayı** (`goodbyedpi.exe`, `WinDivert.dll`, `WinDivert64.sys`) `dpitray.py` ile aynı klasöre koyun. Ardından **yönetici olarak açılmış** bir terminalde:

```bash
python dpitray.py
```

Exe oluşturmak için:

```bash
pip install pyinstaller
pyinstaller goodbyedpiTray.spec
```

## Release çıkarma

`v` ile başlayan bir tag push'landığında GitHub Actions exe'yi derler, GoodbyeDPI'yi indirip SHA256 ile doğrular ve hepsini `GoodbyeDPI-Tray.zip` olarak Release'e ekler:

```bash
git tag v1.0.0
git push origin v1.0.0
```

## Lisans

[MIT](LICENSE). Paketlenen GoodbyeDPI (Apache-2.0) ve WinDivert (LGPLv3) kendi lisanslarına tabidir; lisans metinleri release zip'indeki `licenses/` klasöründedir.
