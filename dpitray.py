import subprocess
import os
import sys
import ctypes
import threading
import time
import pystray
from PIL import Image, ImageDraw

MUTEX_NAME = "Global\\GoodbyeDPITray_SingleInstance_Mutex"
mutex = ctypes.windll.kernel32.CreateMutexW(None, False, MUTEX_NAME)
if ctypes.windll.kernel32.GetLastError() == 183:
    ctypes.windll.user32.MessageBoxW(
        None, "GoodbyeDPI Tray is already running.", "Information", 0x40
    )
    sys.exit(0)


def resource_path(filename):
    if getattr(sys, 'frozen', False):
        return os.path.join(sys._MEIPASS, filename)
    return os.path.join(BASE_DIR, filename)


BASE_DIR = os.path.dirname(os.path.abspath(sys.executable if getattr(sys, 'frozen', False) else __file__))
ICON_PATH = resource_path("app.ico")
GOODBYEDPI_PATH = os.path.join(BASE_DIR, "goodbyedpi.exe")
CREATE_NO_WINDOW = 0x08000000

REQUIRED_FILES = ["goodbyedpi.exe", "WinDivert.dll", "WinDivert64.sys"]

# Sadece GoodbyeDPI 0.2.x'in tanıdığı parametreler. Bilinmeyen bir parametre
# verilirse goodbyedpi usage basıp hemen kapanır.
MODES = [
    {"name": "TTL 3 (Varsayılan)", "args": ["--set-ttl", "3"]},
    {"name": "TTL 5", "args": ["--set-ttl", "5"]},
    {"name": "TTL 7", "args": ["--set-ttl", "7"]},
    {"name": "Auto TTL", "args": ["--auto-ttl"]},
    {"name": "Mod 5 + TTL 5", "args": ["-5", "--set-ttl", "5"]},
    {"name": "Mod 5 + TTL 5 + DNS (Yandex:1253)", "args": [
        "-5", "--set-ttl", "5",
        "--dns-addr", "77.88.8.8", "--dns-port", "1253",
        "--dnsv6-addr", "2a02:6b8::feed:0ff", "--dnsv6-port", "1253",
    ]},
    {"name": "Mod 5 (auto-ttl)", "args": ["-5"]},
    {"name": "Mod 6 (wrong-seq)", "args": ["-6"]},
    {"name": "Mod 7 (wrong-chksum)", "args": ["-7"]},
    {"name": "Mod 9 (GoodbyeDPI varsayılanı)", "args": ["-9"]},
]


def make_status_icon(running, size=64):
    """Uygulama ikonunun sağ alt köşesine küçük bir durum rozeti ekler:
    çalışıyorsa yeşil nokta, durmuşsa kırmızı çarpı."""
    scale = 4  # kenarların yumuşak olması için büyük çizip küçültüyoruz
    big = size * scale
    base = Image.open(ICON_PATH).convert("RGBA").resize((big, big), Image.LANCZOS)
    overlay = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    d = int(big * 0.34)  # rozet çapı (16px tepside ~5px)
    x1, y1 = big - 1, big - 1
    x0, y0 = x1 - d, y1 - d
    outline = int(d * 0.14)

    if running:
        draw.ellipse((x0, y0, x1, y1), fill=(20, 20, 20, 255))
        draw.ellipse(
            (x0 + outline, y0 + outline, x1 - outline, y1 - outline),
            fill=(46, 204, 64, 255),
        )
    else:
        pad = int(d * 0.18)
        stroke = int(d * 0.22)
        lines = [
            ((x0 + pad, y0 + pad), (x1 - pad, y1 - pad)),
            ((x0 + pad, y1 - pad), (x1 - pad, y0 + pad)),
        ]
        for a, b in lines:  # koyu kenar, açık arka planlarda da görünsün
            draw.line((a, b), fill=(20, 20, 20, 255), width=stroke + outline * 2)
        for a, b in lines:
            draw.line((a, b), fill=(230, 40, 40, 255), width=stroke)

    return Image.alpha_composite(base, overlay).resize((size, size), Image.LANCZOS)


ICON_ON = make_status_icon(True)
ICON_OFF = make_status_icon(False)


class DpiApp:
    def __init__(self):
        self.proc = None
        self.current_mode = MODES[0]
        self.error = None

    @property
    def running(self):
        return self.proc is not None and self.proc.poll() is None

    def start(self, mode=None):
        self.stop()
        if mode is not None:
            self.current_mode = mode
        missing = [f for f in REQUIRED_FILES if not os.path.exists(os.path.join(BASE_DIR, f))]
        if missing:
            self.error = (
                f"Eksik dosya: {', '.join(missing)}\n"
                f"GoodbyeDPI zip'indeki x86_64 klasörünün içeriğini şuraya kopyalayın:\n{BASE_DIR}"
            )
            return
        try:
            self.proc = subprocess.Popen(
                [GOODBYEDPI_PATH, *self.current_mode["args"]],
                cwd=BASE_DIR,
                creationflags=CREATE_NO_WINDOW,
            )
        except OSError as exc:
            self.error = str(exc)

    def stop(self):
        # self.proc önce temizlenir ki izleme thread'i bunu beklenmedik kapanma sanmasın
        proc, self.proc = self.proc, None
        if proc is not None:
            try:
                proc.terminate()
                proc.wait(timeout=5)
            except Exception:
                try:
                    proc.kill()
                except Exception:
                    pass

    def restart(self):
        self.stop()
        self.start(self.current_mode)


def refresh(app, icon):
    icon.icon = ICON_ON if app.running else ICON_OFF
    if app.running:
        icon.title = f"GoodbyeDPI ({app.current_mode['name']}) - Çalışıyor"
    else:
        icon.title = f"GoodbyeDPI ({app.current_mode['name']}) - Durdu"
    if app.error:
        icon.notify(app.error, "GoodbyeDPI Tray")
        app.error = None
    icon.update_menu()


def switch_mode(app, icon, mode):
    if app.running:
        app.start(mode)
    else:
        app.current_mode = mode
    refresh(app, icon)


def on_quit(app, icon):
    app.stop()
    icon.stop()


def watch_process(app, icon):
    # goodbyedpi kendi kendine kapanırsa (yanlış parametre, admin yetkisi yok,
    # WinDivert yüklenemedi) kullanıcıya haber ver.
    while True:
        proc = app.proc
        if proc is not None and proc.poll() is not None and app.proc is proc:
            app.error = (
                f"GoodbyeDPI kapandı (çıkış kodu {proc.returncode}). "
                "Yönetici olarak çalıştırdığınızdan emin olun veya başka bir mod deneyin."
            )
            app.proc = None
            refresh(app, icon)
        time.sleep(2)


def setup(icon):
    icon.visible = True
    threading.Thread(target=watch_process, args=(app, icon), daemon=True).start()


def _make_mode_action(mode):
    def action(icon, item):
        switch_mode(app, icon, mode)
    return action


def build_menu(app, icon):
    mode_menu = pystray.Menu(
        *[
            pystray.MenuItem(
                mode["name"],
                _make_mode_action(mode),
                checked=lambda item, m=mode: app.current_mode["name"] == m["name"],
                radio=True,
            )
            for mode in MODES
        ]
    )
    return pystray.Menu(
        pystray.MenuItem("Mod Seçimi", mode_menu),
        pystray.Menu.SEPARATOR,
        pystray.MenuItem(
            "Başlat",
            lambda icon, item: (app.start(), refresh(app, icon)),
            enabled=lambda item: not app.running,
        ),
        pystray.MenuItem(
            "Durdur",
            lambda icon, item: (app.stop(), refresh(app, icon)),
            enabled=lambda item: app.running,
        ),
        pystray.MenuItem(
            "Yeniden Başlat",
            lambda icon, item: (app.restart(), refresh(app, icon)),
            enabled=lambda item: app.running,
        ),
        pystray.Menu.SEPARATOR,
        pystray.MenuItem("Çıkış", lambda icon, item: on_quit(app, icon)),
    )


app = DpiApp()
app.start()

if app.error:
    ctypes.windll.user32.MessageBoxW(None, app.error, "GoodbyeDPI Tray", 0x30)
    sys.exit(1)

icon = pystray.Icon(
    "goodbyedpi",
    ICON_ON if app.running else ICON_OFF,
    f"GoodbyeDPI ({app.current_mode['name']}) - {'Çalışıyor' if app.running else 'Durdu'}",
    menu=build_menu(app, None),
)

icon.run(setup=setup)
