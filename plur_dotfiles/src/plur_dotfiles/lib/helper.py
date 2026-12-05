import re
import platform
from mini import misc
from plur import base_node
from plur import session_wrap

def create_log_params():
    now = misc.now()
    ymd = misc.get_ymd(now)
    hms_f = misc.get_hms_f(now)
    log_dir = '/tmp/plur_dotfiles_log'
    log_params = {
        'log_dir': log_dir,
        'enable_stdout': True,
        'output_log_file_path': f'{log_dir}/{ymd}/output_{hms_f}.log',
        'dont_truncate': False,
        'debug_color': True,
        'debug_log_file_path': f'{log_dir}/{ymd}/debug_{hms_f}.log',
        'delete_mtime_unit': 'day',
        'delete_mtime': 10,
    }
    return log_params

def detect_platform():
    try:
        os_info = platform.freedesktop_os_release()
        pretty_name = os_info.get("PRETTY_NAME", "Unknown Linux")
    except OSError:
        pretty_name = platform.system()
    if re.search('AlmaLinux release 10', pretty_name):
        return 'almalinux10'
    elif re.search('AlmaLinux release 9', pretty_name):
        return 'almalinux9'
    elif re.search('AlmaLinux release 8', pretty_name):
        return 'almalinux8'
    elif re.search('CentOS Linux release 7', pretty_name):
        return 'centos7'
    elif re.search('CentOS Linux release 6', pretty_name):
        return 'centos6'
    elif re.search('Ubuntu 24.04', pretty_name):
        return 'ubuntu noble'
    elif re.search('Ubuntu 26.04', pretty_name):
        return 'ubuntu resolute'
    elif re.search('Ubuntu 22.04', pretty_name):
        return 'ubuntu jammy'
    elif re.search('Ubuntu', pretty_name):
        return 'ubuntu'
    elif re.search('Arch Linux', pretty_name):
        return 'arch'
    return 'almalinux9'

def on_bash(func):
    me = base_node.Me()
    @session_wrap.bash(me, log_params=create_log_params())
    def inner(session):
        session.platform = detect_platform()
        func(session)
    return inner

