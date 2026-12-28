"""Every number the site states, in one place. Change it here, then run build.py."""
TODAY = "2026-12-28"
CHECKED = "December 2026"

# App Store, all storefronts, 28 Dec 2026 (the page shows it; it must not go into the markup:
# Google forbids marking up ratings from other sites).
RATING, RATINGS = "4.7", "about 400"

APP = "https://apps.apple.com/app/video-compressor-kompresso/id6740043017"
DEVELOPER = "https://apps.apple.com/developer/baris-ulas-cukur/id1579769539"
APP_ID = "6740043017"
BASE = "https://kompresso.app"
PRESS = [("Lifehacker", "“This Free iPhone App Is an Easy Way to Compress Videos Offline”", "https://lifehacker.com/tech/this-free-iphone-app-easy-way-compress-videos-offline"),
         ("Reddit", "1,800 upvotes on r/apple", "https://www.reddit.com/r/apple/comments/1jnc5hs/i_built_a_highly_optimized_video_compressor_for/")]

# MB a minute in High Efficiency (HEVC), as iPhones say in Settings > Camera > Record Video.
SOURCES = [("1080p at 30 fps", 1080, 60), ("1080p at 60 fps", 1080, 90), ("4K at 24 fps", 2160, 135),
           ("4K at 30 fps", 2160, 170), ("4K at 60 fps", 2160, 400)]
AUDIO = 0.96      # MB a minute of 128 kbps sound
SLIDER = 0.74     # what the presets do to the bitrate

def after(mb, source, target):
    """MB a minute after compressing: Kompresso's own rule, bitrate in step with the pixels."""
    return round((mb - AUDIO) * (target / source) ** 2 * SLIDER + AUDIO)

# The race on the home page: seconds with and without FastTrack, for a 30-second 4K video on an iPhone 16 Pro.
FAST, NORMAL = 6.2, 10.4
FASTER = 65   # percent, as the app and the App Store say; the race: 10.4 / 6.2 is 68% faster

# What to aim for, in MB. Email: servers count the encoded message, about a third more than the file.
WHATSAPP, DISCORD, EMAIL = 64, 20, 18

def fits(limit, per_minute):
    s = int(limit / per_minute * 60) // 5 * 5
    return f"{s // 60} min {s % 60} s" if s >= 60 and s % 60 else f"{s // 60} min" if s >= 60 else f"{s} s"
