import glob
from pathlib import Path
from . import app
from reciverbot.utils import load_plugins
import logging

logging.basicConfig(format='[%(levelname) 5s/%(asctime)s] %(name)s: %(message)s',
                    level=logging.WARNING)


path = "reciverbot/plugins/*.py"
files = glob.glob(path)
for name in sorted(files):
    with open(name) as a:
        patt = Path(a.name)
        plugin_name = patt.stem
        load_plugins(plugin_name.replace(".py", ""))

print("Successfully deployed!")
print("Enjoy!")



if __name__ == "__main__":
    app.run()