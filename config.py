from pathlib import Path

# -- Path to the png file --
BASE_DIR = Path(__file__).resolve().parent
APP_LOGO_PATH = BASE_DIR / "assets" / "img" / "shield-half.png"
LOCK_LOGO_PATH = BASE_DIR / "assets" / "img" / "lock.png"
ALERT_TRI_PATH = BASE_DIR / "assets" / "img" / "alert.png"

# -- App Name --
APP_TITLE = "MotoPro - Helmet Compliance"

# -- Color Palette --
BG_APP = "#07131d"
DARK_BLUE_BG = "#0B101A"
BLUE_TEXT = "#81B2FC"
WHITE_TEXT = "#F1F5FC"
GREY_TEXT = "#9BAAC0"
BTN_DARK_BLUE = "#223C61"

# -- Font --
SMALL_FONT = ("Inter", 8, "normal")
