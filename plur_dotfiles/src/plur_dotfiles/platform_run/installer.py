import os
import sys
from mini.menu import get_y_n, choose_num
from mini.ansi_colors import red, cyan
from plur import base_shell
from plur_dotfiles.clitools import nvim, tmux
DOTDIR_PATH = os.environ.get('DOTDIR_PATH') 
if not DOTDIR_PATH:
    print(red('env DOTDIR_PATH is needed'))
    sys.exit(1)

def install_not_pkgs(session, pkgs):
    platform = session.platform
    if platform == 'almalinux10':
        if 'tmux' in pkgs:
            pkgs.remove('tmux')
            tmux.install_tmux_appimage()(session)
        if 'zoxide' in pkgs:
            pkgs.remove('zoxide')
            base_shell.run(session, 'curl -sSfL https://raw.githubusercontent.com/ajeetdsouza/zoxide/main/install.sh | sh')
    if 'ghostty' in pkgs:
        if 'mddog' in pkgs:
            pkgs.remove('mddog')
            base_shell.run(session, 'curl -fsSL https://mddog.pages.dev/install.sh | sh')
    if 'herdr' in pkgs:
        pkgs.remove('herdr')
        base_shell.run(session, 'curl -fsSL https://herdr.dev/install.sh | sh')
    return pkgs

def run(session):
    base_pkgs = ['vim', 'tmux', 'fzf']
    platform = session.platform
    if platform == 'almalinux10':
        adv_pkgs = ['herdr', 'zoxide']
    elif platform == 'ubuntu resolute':
        adv_pkgs = ['ghostty', 'mddog', 'herdr', 'zoxide']
    elif platform.startswith('arch'):
        adv_pkgs = ['ghostty', 'mddog', 'herdr', 'zoxide']
    elif platform.startswith('fedora'):
        adv_pkgs = ['ghostty', 'mddog', 'herdr', 'zoxide']
    else:
        adv_pkgs = ['herdr', 'zoxide']
    description = f"""
    platform: {platform}

    This will install
    neovim, python(uv), nodejs, and"""
    print(cyan(description))
    select_list = [
        base_pkgs,
        base_pkgs + adv_pkgs,
    ]
    num = choose_num([', '.join(pkg) for pkg in select_list])
    pkgs = select_list[num]
    if get_y_n("Do you want to continue?"):
        pkgs = install_not_pkgs(session, pkgs)
        nvim.install_appimage(additional_pkgs=pkgs)(session)
        lines = [
            'eval "$(uv generate-shell-completion bash)"',
            'eval "$(zoxide init bash)"'
        ]
        _ = [base_shell.append_bashrc(session, line) for line in lines]
        tmux.setup_tmux(session)
        base_shell.run(session, f'bash {DOTDIR_PATH}/dotsetup.sh')
        base_shell.run(session, f'bash {DOTDIR_PATH}/nvsetup.sh')

