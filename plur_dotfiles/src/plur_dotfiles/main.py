from plur_dotfiles.lib import helper
from plur_dotfiles.platform_run import installer


if __name__ == "__main__":
    helper.on_bash(installer.run)()

