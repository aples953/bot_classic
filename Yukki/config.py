from os import getenv

from dotenv import load_dotenv

load_dotenv()

# VARS

get_queue = {}
STRING = getenv("STRING_SESSION", "BAHDkxIAPtrt-FYwL43IG56ACM4AZfYNA2SW7Vl9IcXQDSn_h0y2MEVZhm2bHQANHGk8_SHWTd44A6ZYpejY4MkDjLXTsRNL6OcZdxtTgj9pPMbo3c4gSvkpxmfxbSqcOEKAw5MrWO3maHIy62xP-sk8Iz-Z-9z3VglyYvBx7RmBgB3yuxbYQiyYGtCGdhN5IPPn2vD74xxJg-abUkr0jjzkAyhrnAjLKmFuQa-8OenASSwsP4OqBdbeZ61RWXlMKHy50F_Ci0XqPhFjZdtkPuooBiIkmoNvDXSw_kJJI0ZG-4BiZnTgIJAo01uPFAAq9rQTJ2c1XrhYjlal3ycFpziM3diwyQAAAAGPKXBnAA-sLDdsnwtO0Ppb8GpIoaMLEvf1kbuEBxqAFochWbcD3uR6UlPvp8DQgHSQ9W_Z_8_6nGwxGkNUv-7faKj0VrnVFRYA8sNnGGOJZPyIzx13_JqQvUb1lWn67PvT7HTteqAMqXuLgBSAewCJLuKF2crYqeCojJLv0JBU2n3MJCoRd6KWjp8mwboCqt0IG2H3fjNXZuNlvfx-OANszqOWEohAAAAAU0hUXYA")
BOT_TOKEN = getenv("BOT_TOKEN" ,"5947463448:AAGoOQ8GRiSH_NHDgrAcs4L-fvMcd0A-aVk")
API_ID = int(getenv("API_ID", "21796447"))
API_HASH = getenv("API_HASH","c9b9855f6f8be93209673bf4ee7a58cb")
DURATION_LIMIT_MIN = int(getenv("DURATION_LIMIT", "999999"))
ASSISTANT_PREFIX = list(getenv("ASSISTANT_PREFIX", ".").split())
MONGO_DB_URI = getenv("MONGO_DB_URI","mongodb+srv://logesh:logesh@cluster0.z75dh.mongodb.net/myFirstDatabase?retryWrites=true&w=majority")
SUDO_USERS = list(map(int, getenv("SUDO_USERS", "1955509952").split()))
OWNER_ID = list(map(int, getenv("OWNER_ID", "1955509952").split()))
LOG_GROUP_ID = int(getenv("LOG_GROUP_ID", "-1001759657140"))
MUSIC_BOT_NAME = getenv("MUSIC_BOT_NAME","Logi")
if str(getenv("SUPPORT_CHANNEL")).strip() == "":
    SUPPORT_CHANNEL = None
else:
    SUPPORT_CHANNEL = str(getenv("SUPPORT_CHANNEL"))
if str(getenv("SUPPORT_GROUP")).strip() == "":
    SUPPORT_GROUP = None
else:
    SUPPORT_GROUP = str(getenv("SUPPORT_GROUP"))
