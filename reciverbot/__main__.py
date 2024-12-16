import glob
from pathlib import Path
from reciverbot import app, logger
from reciverbot.utils import load_plugins
import logging

# logging.basicConfig(format='[%(levelname) 5s/%(asctime)s] %(name)s: %(message)s',
#                     level=logging.INFO)


path = "reciverbot/plugins/*.py"
files = glob.glob(path)
for name in sorted(files):
    with open(name) as a:
        patt = Path(a.name)
        plugin_name = patt.stem
        load_plugins(plugin_name.replace(".py", ""))

logger.info("Bot is starting...")



if __name__ == "__main__":
    app.run()