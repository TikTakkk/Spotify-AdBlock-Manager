import os
import sys
import ctypes
import shutil
import tkinter as tk
from tkinter import messagebox
import subprocess

# ─── CONSTANTES ────────────────────────────────────────────────────────────────
HOSTS_PATH  = r"C:\Windows\System32\drivers\etc\hosts"
BACKUP_PATH = r"C:\Windows\System32\drivers\etc\hosts.bak"

AD_DOMAINS = [
    "0.0.0.0 adserver.adtechus.com",
    "0.0.0.0 ads-fa.spotify.com",
    "0.0.0.0 analytics.spotify.com",
    "0.0.0.0 audio-ak-spotify-com.akamaized.net",
    "0.0.0.0 b.scorecardresearch.com",
    "0.0.0.0 bounceexchange.com",
    "0.0.0.0 bs.serving-sys.com",
    "0.0.0.0 content.bitsontherun.com",
    "0.0.0.0 core.insightexpressai.com",
    "0.0.0.0 crashdump.spotify.com",
    "0.0.0.0 d2gi794rl0y7u.cloudfront.net",
    "0.0.0.0 d3rt1990lpmkn.cloudfront.net",
    "0.0.0.0 doubleclick.net",
    "0.0.0.0 ds.serving-sys.com",
    "0.0.0.0 googleads.g.doubleclick.net",
    "0.0.0.0 googleadservices.com",
    "0.0.0.0 gtm.oas-pivotal.com",
    "0.0.0.0 log.spotify.com",
    "0.0.0.0 media-match.com",
    "0.0.0.0 omaze.com",
    "0.0.0.0 pagead2.googlesyndication.com",
    "0.0.0.0 partner.googleadservices.com",
    "0.0.0.0 pubads.g.doubleclick.net",
    "0.0.0.0 redirector.gvt1.com",
    "0.0.0.0 s0.2mdn.net",
    "0.0.0.0 securepubads.g.doubleclick.net",
    "0.0.0.0 spclient.wg.spotify.com",
    "0.0.0.0 v.jwpcdn.com",
    "0.0.0.0 video-ad-stats.googlesyndication.com",
    "0.0.0.0 weblb-wg.gslb.spotify.com",
    "0.0.0.0 www.omaze.com"
]

# ─── COULEURS & POLICES ─────────────────────────────────────────────────────────
BG_DARK     = "#0D0D0D"
BG_CARD     = "#181818"
BG_HOVER    = "#242424"
GREEN       = "#1DB954"
GREEN_DARK  = "#169E46"
RED         = "#E8375A"
RED_DARK    = "#C0274A"
TEXT_WHITE  = "#FFFFFF"
TEXT_GREY   = "#B3B3B3"
TEXT_MUTED  = "#535353"

# ─── ADMIN ─────────────────────────────────────────────────────────────────────
def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def run_as_admin():
    ctypes.windll.shell32.ShellExecuteW(
        None, "runas", sys.executable, " ".join(sys.argv), None, 1
    )
    sys.exit()

# ─── LOGIQUE BLOQUER / DÉBLOQUER ────────────────────────────────────────────────
def get_status():
    try:
        with open(HOSTS_PATH, "r") as f:
            content = f.read()
        return any(d in content for d in AD_DOMAINS)
    except:
        return False

def flush_dns():
    subprocess.run("ipconfig /flushdns", shell=True, capture_output=True)

def enable_blocker():
    try:
        if not os.path.exists(BACKUP_PATH):
            shutil.copy2(HOSTS_PATH, BACKUP_PATH)
        with open(HOSTS_PATH, "r") as f:
            content = f.read()
        needed = [d for d in AD_DOMAINS if d not in content]
        if needed:
            with open(HOSTS_PATH, "a") as f:
                f.write("\n" + "\n".join(needed) + "\n")
        flush_dns()
        return True, f"{len(AD_DOMAINS)} domaines bloques"
    except Exception as e:
        return False, str(e)

def disable_blocker():
    try:
        if os.path.exists(BACKUP_PATH):
            shutil.copy2(BACKUP_PATH, HOSTS_PATH)
        else:
            with open(HOSTS_PATH, "r") as f:
                lines = f.readlines()
            clean = [l for l in lines if not any(d in l for d in AD_DOMAINS)]
            with open(HOSTS_PATH, "w") as f:
                f.writelines(clean)
        flush_dns()
        return True, "Blocage desactive"
    except Exception as e:
        return False, str(e)

# ─── ÉLÉMENT GRAPHIQUE : BOUTON ARRONDI (Canvas) ──────────────────────────────
class RoundedButton(tk.Canvas):
    def __init__(self, parent, text, color, hover_color, command, width=220, height=44, radius=22, **kwargs):
        super().__init__(parent, width=width, height=height, bg=BG_CARD,
                         highlightthickness=0, bd=0, **kwargs)
        self.color       = color
        self.hover_color = hover_color
        self.command     = command
        self.width       = width
        self.height      = height
        self.radius      = radius
        self.text_str    = text
        self._draw(color)
        self.bind("<Enter>",        self._on_enter)
        self.bind("<Leave>",        self._on_leave)
        self.bind("<ButtonRelease-1>", self._on_click)

    def _draw(self, fill):
        self.delete("all")
        r, w, h = self.radius, self.width, self.height
        self.create_arc(0, 0, 2*r, 2*r, start=90, extent=90, fill=fill, outline="")
        self.create_arc(w-2*r, 0, w, 2*r, start=0, extent=90, fill=fill, outline="")
        self.create_arc(0, h-2*r, 2*r, h, start=180, extent=90, fill=fill, outline="")
        self.create_arc(w-2*r, h-2*r, w, h, start=270, extent=90, fill=fill, outline="")
        self.create_rectangle(r, 0, w-r, h, fill=fill, outline="")
        self.create_rectangle(0, r, w, h-r, fill=fill, outline="")
        self.create_text(w//2, h//2, text=self.text_str, fill=TEXT_WHITE,
                         font=("Helvetica", 11, "bold"))

    def _on_enter(self, e):  self._draw(self.hover_color)
    def _on_leave(self, e):  self._draw(self.color)
    def _on_click(self, e):
        self._draw(self.color)
        if self.command:
            self.command()

    def update_text(self, text):
        self.text_str = text
        self._draw(self.color)

# ─── APPLICATION PRINCIPALE ────────────────────────────────────────────────────
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Spotify AdBlock Manager")
        self.resizable(False, False)
        self.configure(bg=BG_DARK)
        self._center(400, 600)
        self._remove_titlebar()
        self._build_ui()
        self.refresh_status()

    def _center(self, w, h):
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        x  = (sw - w) // 2
        y  = (sh - h) // 2
        self.geometry(f"{w}x{h}+{x}+{y}")

    def _remove_titlebar(self):
        # Barre de titre personnalisée
        self.overrideredirect(True)
        bar = tk.Frame(self, bg="#111111", height=36)
        bar.pack(fill="x", side="top")
        bar.bind("<ButtonPress-1>",   self._start_move)
        bar.bind("<ButtonRelease-1>", self._stop_move)
        bar.bind("<B1-Motion>",       self._do_move)

        title_lbl = tk.Label(bar, text="Spotify AdBlock Manager", bg="#111111",
                             fg=TEXT_GREY, font=("Helvetica", 9))
        title_lbl.pack(side="left", padx=12, pady=8)
        title_lbl.bind("<ButtonPress-1>",   self._start_move)
        title_lbl.bind("<ButtonRelease-1>", self._stop_move)
        title_lbl.bind("<B1-Motion>",       self._do_move)

        close_btn = tk.Label(bar, text="✕", bg="#111111", fg=TEXT_MUTED,
                             font=("Helvetica", 12), cursor="hand2")
        close_btn.pack(side="right", padx=12)
        close_btn.bind("<Enter>", lambda e: close_btn.config(fg=TEXT_WHITE))
        close_btn.bind("<Leave>", lambda e: close_btn.config(fg=TEXT_MUTED))
        close_btn.bind("<Button-1>", lambda e: self.destroy())

    # Drag window
    def _start_move(self, e): self._drag_x = e.x; self._drag_y = e.y
    def _stop_move(self, e):  self._drag_x = None; self._drag_y = None
    def _do_move(self, e):
        dx = e.x - self._drag_x
        dy = e.y - self._drag_y
        self.geometry(f"+{self.winfo_x()+dx}+{self.winfo_y()+dy}")

    def _build_ui(self):
        main = tk.Frame(self, bg=BG_DARK)
        main.pack(fill="both", expand=True, padx=24, pady=8)

        # ── Logo / Icône ──
        logo_frame = tk.Frame(main, bg=BG_DARK)
        logo_frame.pack(pady=(4, 0))
        logo = tk.Label(logo_frame, text="🎵", bg=BG_DARK, font=("Segoe UI Emoji", 36))
        logo.pack()

        # ── Titre ──
        tk.Label(main, text="AdBlock Spotify", bg=BG_DARK, fg=TEXT_WHITE,
                 font=("Helvetica", 18, "bold")).pack(pady=(2, 0))
        tk.Label(main, text="Gestion du blocage des publicites", bg=BG_DARK,
                 fg=TEXT_GREY, font=("Helvetica", 9)).pack(pady=(2, 8))

        # ── Carte statut ──
        card = tk.Frame(main, bg=BG_CARD, padx=20, pady=10)
        card.pack(fill="x", pady=(0, 10))

        tk.Label(card, text="STATUT ACTUEL", bg=BG_CARD, fg=TEXT_MUTED,
                 font=("Helvetica", 8, "bold")).pack()

        self.status_dot = tk.Label(card, text="●", bg=BG_CARD,
                                   font=("Helvetica", 22, "bold"))
        self.status_dot.pack(pady=(4, 0))

        self.status_label = tk.Label(card, text="Vérification...", bg=BG_CARD,
                                     fg=TEXT_GREY, font=("Helvetica", 13, "bold"))
        self.status_label.pack()

        self.domains_label = tk.Label(card, text="", bg=BG_CARD, fg=TEXT_MUTED,
                                      font=("Helvetica", 9))
        self.domains_label.pack(pady=(2, 0))

        # ── Séparateur ──
        sep = tk.Frame(main, bg=BG_HOVER, height=1)
        sep.pack(fill="x", pady=4)

        # ── Boutons ──
        btns = tk.Frame(main, bg=BG_DARK)
        btns.pack(pady=4)

        self.btn_enable = RoundedButton(btns, "  ACTIVER LE BLOCAGE",
                                        GREEN, GREEN_DARK, self._on_enable,
                                        width=240, height=44)
        self.btn_enable.pack(pady=5)

        self.btn_disable = RoundedButton(btns, "  DESACTIVER LE BLOCAGE",
                                         RED, RED_DARK, self._on_disable,
                                         width=240, height=44)
        self.btn_disable.pack(pady=5)

        # ── Log d'activité ──
        tk.Frame(main, bg=BG_HOVER, height=1).pack(fill="x", pady=6)

        tk.Label(main, text="JOURNAL D'ACTIVITE", bg=BG_DARK, fg=TEXT_MUTED,
                 font=("Helvetica", 8, "bold")).pack(anchor="w")

        self.log_text = tk.Text(main, height=5, bg=BG_CARD, fg=TEXT_GREY,
                                font=("Consolas", 9), bd=0, state="disabled",
                                wrap="word", insertbackground=TEXT_WHITE)
        self.log_text.pack(fill="x", pady=(4, 4))

        # ── Footer ──
        tk.Label(main, text="by TikTakkk  •  Methode Hosts  •  0% CPU/RAM",
                 bg=BG_DARK, fg=TEXT_MUTED, font=("Helvetica", 8)).pack(pady=(4, 0))

    def _log(self, msg, color=TEXT_GREY):
        self.log_text.config(state="normal")
        self.log_text.insert("end", f"> {msg}\n")
        self.log_text.see("end")
        self.log_text.config(state="disabled")

    def refresh_status(self):
        active = get_status()
        if active:
            self.status_dot.config(fg=GREEN)
            self.status_label.config(text="Blocage ACTIF", fg=GREEN)
            self.domains_label.config(text=f"{len(AD_DOMAINS)} domaines bloques")
        else:
            self.status_dot.config(fg=RED)
            self.status_label.config(text="Blocage INACTIF", fg=RED)
            self.domains_label.config(text="Les pubs ne sont pas bloquees")

    def _on_enable(self):
        self._log("Activation du blocage en cours...")
        ok, msg = enable_blocker()
        if ok:
            self._log(f"Succes : {msg}", GREEN)
            self._log("Cache DNS vide. Relancez Spotify !")
        else:
            self._log(f"Erreur : {msg}", RED)
        self.refresh_status()

    def _on_disable(self):
        self._log("Desactivation du blocage en cours...")
        ok, msg = disable_blocker()
        if ok:
            self._log(f"Succes : {msg}", GREEN)
            self._log("Cache DNS vide. Les pubs vont revenir.")
        else:
            self._log(f"Erreur : {msg}", RED)
        self.refresh_status()


# ─── ENTRY POINT ───────────────────────────────────────────────────────────────
if not is_admin():
    run_as_admin()

app = App()
app.mainloop()
