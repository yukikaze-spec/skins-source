import atexit
import base64 as _th_b64
import binascii as _hs_bin
import builtins
import copy
import errno as _errno
import fnmatch as _fnm
import glob
import gzip as _hs_gzip
import hashlib
import importlib
import io
import itertools as _hs_it
import locale as _locale
import math as _hs_math
import os
import pathlib as _pathlib
import random
import re
import re as _th_re
import shutil
import site
import stat as _stat
import struct
import subprocess
import sys
import time
import unicodedata
import xml.etree.ElementTree as ET
import zipfile
import zlib as _hs_zlib
from collections import Counter as _hs_Counter
from io import BytesIO
from os import listdir, remove
from os.path import join
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Union
from xml.dom import minidom
REQUIRED_MODULES = (('chardet', 'chardet'), ('zstandard', 'zstandard'))
_INSTALLED_NOW = []
_INSTALL_FAILED = []

def _boot_log(label, code, msg):
    try: tty = sys.stdout.isatty() and (not os.environ.get('NO_COLOR'))
    except Exception: tty = False
    if tty: sys.stdout.write(f'\x1b[1;38;5;231m[\x1b[1;38;5;{code}m{label.ljust(6)}\x1b[1;38;5;231m]\x1b[0m \x1b[1;38;5;{code}m{msg}\x1b[0m\n')
    else: sys.stdout.write(f'[{label.ljust(6)}] {msg}\n')
    sys.stdout.flush()

def _refresh_paths():
    try:
        user_site = site.getusersitepackages()
        if user_site and os.path.isdir(user_site) and (user_site not in sys.path): site.addsitedir(user_site)
    except Exception: pass
    importlib.invalidate_caches()

def _pip(args):
    cmd = [sys.executable, '-m', 'pip', 'install', '--disable-pip-version-check', '--no-input'] + args
    try:
        r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors='replace')
        return (r.returncode == 0, r.stdout or '')
    except Exception as e: return (False, str(e))

def _ensure_pip():
    try:
        r = subprocess.run([sys.executable, '-m', 'pip', '--version'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if r.returncode == 0: return True
    except Exception: pass
    _boot_log('WARN', 226, 'ไม่พบ pip → กำลังติดตั้งด้วย ensurepip')
    try: subprocess.run([sys.executable, '-m', 'ensurepip', '--upgrade'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception: return False
    return True

def ensure_module(name_import, name_pip=None):
    name_pip = name_pip or name_import
    try: return importlib.import_module(name_import)
    except ImportError: pass
    _boot_log('INFO', 226, f'ติดตั้งอัตโนมัติ: pip install {name_pip}')
    if not _ensure_pip():
        _boot_log('ERROR', 196, f'ติดตั้ง {name_pip} ไม่ได้ (ไม่มี pip)')
        _INSTALL_FAILED.append(name_pip)
        return None
    out = ''
    for extra in ([], ['--user'], ['--break-system-packages']):
        ok, out = _pip(extra + [name_pip])
        _refresh_paths()
        try:
            mod = importlib.import_module(name_import)
            _boot_log('INFO', 46, f'Installed : {name_pip} ✔')
            _INSTALLED_NOW.append(name_pip)
            return mod
        except ImportError: continue
    last = [ln for ln in out.strip().splitlines() if ln.strip()][-1:] or ['ไม่ทราบสาเหตุ']
    _boot_log('ERROR', 196, f'ติดตั้ง {name_pip} ไม่สำเร็จ: {last[0][:120]}')
    _boot_log('WARN', 226, f'ลองเองได้: "{sys.executable}" -m pip install {name_pip}')
    _INSTALL_FAILED.append(name_pip)
    return None

class _ChardetFallback:
    @staticmethod
    def detect(data):
        for enc in ('utf-8-sig', 'utf-8', 'utf-16', 'cp874', 'latin-1'):
            try:
                data.decode(enc)
                return {'encoding': enc, 'confidence': 0.5, 'language': ''}
            except Exception: continue
        return {'encoding': 'utf-8', 'confidence': 0.0, 'language': ''}
_LOADED = {n: ensure_module(n, p) for n, p in REQUIRED_MODULES}
chardet = _LOADED['chardet']
if chardet is None:
    chardet = _ChardetFallback()
    sys.modules['chardet'] = chardet
zstd = _LOADED['zstandard']
try:
    import zstandard as zstd
    HAS_ZSTD = True
except ImportError: HAS_ZSTD = False
guids = []
guid_patterns = []
global_patterns = []
patterns = []
list_skins_evo = {11604, 11620, 15004, 16707}
CREDIT_COPYRIGHT = 'ALL RIGHTS RESERVED BY YUKI'
CREDIT_GITHUB = 'https://github.com/Kieranwallace-design'
CREDIT_DISCORD = 'https://discord.gg/hBuFGEu8uv'
CREDIT_AUTHOR = 'MOD_BY_YUKI_2077'
KB_CA_NEEDED = ('commonresource/Back.xml', 'commonresource/HasteE1.xml', 'commonresource/HasteE1_leave.xml', 'commonresource/DanceBullet.xml', 'PassiveResource/RedBuff_Slow.xml')
KB_CA_SPECIAL = ('commonresource/DanceBullet.xml', 'PassiveResource/RedBuff_Slow.xml')
K_CA_DIR = os.path.join('Ages', 'CommonActions')
K_TASKS_DIR = 'Tasks'
K_OUT_FOLDERS = ('Ages', 'assetbundle', 'AssetRefs', 'Databin', 'Prefab_Characters', 'Thanos')
K_ZIP_DIR = 'PACKS_MODSKINS'
_ORGAN_EDITED = None
_SENIOR_EDITED = None
_COVER_MODE = '2'
_THANOS_EDITED = set()
_THANOS_CHECKED = False
_IFIX_CHANGED = {}
def zstd_dict(): return b'7\xa40\xec\xe7UC\x0bM\x10@\xae\xa6\xe9P\xaa\xffPL\x8d\xe1Tn)\xb7Dr\xbb\xecH\xaclT)(((((\xa0\xa2\xa0CU(G\x01\x18\x08r\x18\x11\x11\x9a]k\xd3\x8a:\x16\xa9\x89\xe8%\xc2\xde{\xef\xbd\xa5\x8e\xae\xdb2\xaa\x8ee\x99\x85a\xf0\xf9\xf1#\x9b\x02\x83\x05\x19\x0c\x08\x06\x05b\xa1`\x96\xc6\x81\xac}\x04D\xe4\xe1\xa4\xc3\x01\xe2`A\xc1\xe0`\xc1\xa0\xc0\xa0`0\x10\x08\x03\xc3\xc0@(\x10\x06\x80\xc2\xc2@ \x1c\n\x07D\x82\xf48\xe9\x96\x1b\x00\xd4\x0e\x11\x06\x1d\x8bA\x901\xc6\x18bH\x19\x00 \x00\x00\x00\x00\x01\x00\x00\x00\x04\x00\x00\x00\x08\x00\x00\x00mName="" useRefParam="false"/>\n\t\t\t\t<Enum name="checkOPType" value="3" refParamName="" useRefParam="false">\n\t\t\t\t\t<uint name="\xe4\xb8\x8d\xe6\xaf\x94\xe8\xbe\x83"/>\n\t\t\t\t\t<uint name="\xe5\xb0\x8f\xe4\xba\x8e"/>\n\t\t\t\t\t<uint name="\xe5\xb0\x8f\xe7\xad\x89\xe4\xba\x8e"/>\n\t\t\t\t\t<uint name="\xe7\xad\x89\xe4\xba\x8e"/>\n\t\t\t\t\t<uint name="\xe5\xa4\xa7\xe4\xba\x8e"/>\n\t\t\t\t\t<uint name="\xe5\xa4\xa7\xe7\xad\x89\xe4\xba\x8e"/>\n\t\t\t\t</Enum>\n\t\t\t\t<int name="skillCombineLevel" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<TemplateObject name="skillCombineSrcId" objectName="None" id="-1" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bCheckSkillMark" value="false" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="HitTriggerDuration14" eventType="HitTriggerDuration" guid="38f874e2-e64b-478d-be55-fc7453046e1c" enabled="true" refParamName="" useRefParam="false" r="0.183" g="1.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Condition id="8" guid="1b06b263-6aa9-4007-a2cb-116a920b9312" status="true"/>\n\t\t\t<Event eventName="HitTriggerDuration" time="0.200" lenid="42a1f1d4-ad56-4ce4-98a3-e8d44d584741" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="alsoStopNotStartedTrack" value="false" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="StopTrack0" eventType="StopTrack" guid="8013dc81-a485-4567-bc08-9e0ec7d7cd99" enabled="true" refParamName="" useRefParam="false" r="0.000" g="1.000" b="0.017" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Condition id="4" guid="42a1f1d4-ad56-4ce4-98a3-e8d44d584741" status="true"/>\n\t\t\t<Event eventName="StopTrack" time="0.000" isDuration="false">\n\t\t\t\t<TrackObject name="trackId" id="0" guid="c890e4ed-8300-4e21-8d66-757283ec3cc0" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="alsoStopNotStartedTrack" value="false" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="StopTrack1" eventType="StopTrack" guid="8633109d-53e5-4931-87b1-bf3472773aed" enabled="true" refParamName="" useRefParam="false" r="0.000" g="1.000" b="0.633" exe\t\t\t<uint name="\xe7\x89\xb9\xe6\xae\x8a\xe6\x95\x88\xe6\x9e\x9c\xe8\xb0\xa6\xe8\xae\xa9"/>\n\t\t\t\t\t<uint name="\xe5\x90\xb8\xe6\x94\xb6\xe4\xbc\xa4\xe5\xae\xb3\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe8\x87\xaa\xe6\x9d\x80"/>\n\t\t\t\t\t<uint name="\xe6\xb6\x88\xe9\x99\xa4\xe4\xbc\xa4\xe5\xae\xb3"/>\n\t\t\t\t\t<uint name="\xe5\xbb\xb6\xe8\xbf\x9f\xe4\xbc\xa4\xe5\xae\xb3"/>\n\t\t\t\t\t<uint name="Buff\xe6\x88\x96\xe5\x8d\xb0\xe8\xae\xb0\xe5\xbf\xab\xe7\x85\xa7"/>\n\t\t\t\t\t<uint name="\xe6\x81\xa2\xe5\xa4\x8dBuff\xe6\x88\x96\xe5\x8d\xb0\xe8\xae\xb0\xe5\xbf\xab\xe7\x85\xa7"/>\n\t\t\t\t\t<uint name="\xe6\x94\xb9\xe5\x8f\x98\xe5\xb0\x84\xe7\xa8\x8b"/>\n\t\t\t\t</Enum>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="CheckSkillCombineConditionTick1" eventType="CheckSkillCombineConditionTick" guid="bc7f4540-c6d9-4813-88cb-990e1d8abf7f" enabled="true" refParamName="" useRefParam="false" r="1.000" g="0.433" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Event eventName="CheckSkillCombineConditionTick" time="0.000" isDuration="false">\n\t\t\t\t<TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bCurrentBuffId" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="skillCombineId" value="136001" refParamName="" useRefParam="false"/>\n\t\t\t\t<Enum name="checkOPType"ame="" useRefParam="false" />\r\n\t\t\t\t<bool name="forbidEnergyRecover" value="false" refParamName="" useRefParam="false" />\r\n\t\t\t\t<bool name="forbidMoveButRotate" value="false" refParamName="" useRefParam="false" />\r\n\t\t\t\t<int name="rotateSpeed" value="720" refParamName="" useRefParam="false" />\r\n\t\t\t\t<bool name="forbidCollisionDetection" value="false" refParamName="" useRefParam="false" />\r\n\t\t\t</Event>\r\n\t\t</Track>\r\n\t\t<Track trackName="PlayAnimDuration0" eventType="PlayAnimDuration" guid="4abae504-d3a2-4370-a0a8-255fde6c84d5" enabled="true" useRefParam="false" refParamName="" r="0.000" g="1.000" b="0.700" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\r\n\t\t\t<Condition id="0" guid="efdb163c-b41c-4d39-b682-49e0e463281a" status="true" />\r\n\t\t\t<Event eventName="PlayAnimDuration" time="0.000" length="0.500" isDuration="true">\r\n\t\t\t\t<TemplateObject name="targetId" objectName="target" id="1" isTemp="false" refParamName="" useRefParam="false" />\r\n\t\t\t\t<String name="clipName" value="Hit" refP/Languages/EN_Tencent_EU/image/smallbag/1005.png\x00X\x00\x00\x00https://image.ngame.proximabeta.com/eoa/Languages/EN_Tencent_EU/image/smallbag/1005.png\x00X\x00\x00\x00https://image.ngame.proximabeta.com/eoa/Languages/EN_Tencent_EU/image/smallbag/1005.png\x00\xbb\x01\x00\x00J\x00\x00\x00\x17\x00\x00\x00Terms_Of_Service_Title\x00\r\x00\x00\x00\xe6\x9c\x8d\xe5\x8a\xa1\xe6\x9d\xa1\xe6\xac\xbe\x00\r\x00\x00\x00\xe6\x9c\x8d\xe5\x8b\x99\xe6\xa2\x9d\xe6\xac\xbe\x00\r\x00\x00\x00\xe6\x9c\x8d\xe5\x8a\xa1\xe6\x9d\xa1\xe6\xac\xbe\x00\x1c\x00\x00\x00\xc4\x90i\xe1\xbb\x81u kho\xe1\xba\xa3n d\xe1\xbb\x8bch v\xe1\xbb\xa5\x00=\x00\x00\x00\xe0\xb9\x80\xe0\xb8\x87\xe0\xb8\xb7\xe0\xb9\x88\xe0\xb8\xad\xe0\xb8\x99\xe0\xb9\x84\xe0\xb8\x82\xe0\xb8\x81\xe0\xb8\xb2\xe0\xb8\xa3\xe0\xb9\x83\xe0\xb8\xab\xe0\xb9\x89\xe0\xb8\x9a\xe0\xb8\xa3\xe0\xb8\xb4\xe0\xb8\x81\xe0\xb8\xb2\xe0\xb8\xa3\x00\x11\x00\x00\x00\xec\x84\x9c\xeb\xb9\x84\xec\x8a\xa4 \xec\x95\xbd\xea\xb4\x80\x00\r\x00\x00\x00\xe6\x9c\x8d\xe5\x8a\xa1\xe6\x9d\xa1\xe6\xac\xbe\x00\r\x00\x00\x00\xe6\x9c\x8d\xe5\x8a\xa1\xe6\x9d\xa1\xe6\xac\xbe\x00\r\x00\x00\x00\xe6\x9c\x8d\xe5\x8a\xa1\xe6\x9d\xa1\xe6\xac\xbe\x00\r\x00\x00\x00\xe6\x9c\x8d\xe5\x8a\xa1\xe6\x9d\xa1\xe6\xac\xbe\x00\r\x00\x00\x00\xe6\x9c\x8d\xe5\x8a\xa1\xe6\x9d\xa1\xe6\xac\xbe\x00\r\x00\x00\x00\xe6\x9c\x8d\xe5\x8a\xa1\xe6\x9d\xa1\xe6\xac\xbe\x00\r\x00\x00\x00\xe6\x9c\x8d\xe5\x8a\xa1\xe6\x9d\xa1\xe6\xac\xbe\x00\r\x00\x00\x00\xe6\x9c\x8d\xe5\x8a\xa1\xe6\x9d\xa1\xe6\xac\xbe\x00\r\x00\x00\x00\xe6\x9c\x8d\xe5\x8a\xa1\xe6\x9d\xa1\xe6\xac\xbe\x00\r\x00\x00\x00\xe6\x9c\x8d\xe5\x8a\xa1\xe6\x9d\xa1\xe6\xac\xbe\x00\r\x00\x00\x00\xe6\x9c\x8d\xe5\x8a\xa1\xe6\x9d\xa1\xe6\xac\xbe\x00\x12\x00\x00\x00Ketentuan Layanan\x00\r\x00\x00\x00\xe6\x9c\x8d\xe5\x8a\xa1\xe6\x9d\xa1\xe6\xac\xbe\x00\r\x00\x00\x00\xe5\x88\xa9\xe7\x94\xa8\xe8\xa6\x8f\xe7\xb4\x84\x00g\x13\x00\x00K\x00\x00\x00\x16\x00\x00\x00Terms_Of_Service_Text\x00\x15\x01\x00\x00\xe6\x9c\x8d\xe5\x8a\xa1\xe6\x9d\xa1\xe6\xac\xbe\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\xe5\x86\x85\xe5\xae\xb9\x00\x15\x01\x00\x00\xe6\x9c\x8d\xe5\x8b\x99\xe6\xa2\x9d\xe6\xac\xbe\xe5\x85\xa7\xe5\xae\xb9\xe5\x85\xa7\xe5\xae\xb9\xe5\xbc\x89"/>\n\t\t\t\t</Enum>\n\t\t\t\t<int name="collisionCheckDistanceOffset" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="collisionCheckWidth" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bInteruptOtherMove" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bProtectInteruptedByOtherMove" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bIsAreaLimitedToBeMoveDone" value="true" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="SpawnObjectDuration0" eventType="SpawnObjectDuration" guid="d7e3a6f9-943b-4dda-9650-7a88a29698f8" enabled="true" refParamName="" useRefParam="false" r="1.000" g="0.000" b="0.783" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Event eventName="SpawnObjectDuration" time="0.233" length="0.300" isDuration="true">\n\t\t\t\t<TemplateObject name="targetId" objectName="bullet" id="2" isTemp="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<TemplateObject name="parentId" ob\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x01\x00\x00^KL\x00\x14\x00\x00\x000AF0A00F2605E9BB_##\x00\x00\x00\x14\x00\x00\x00349C21E70FD859FE_##\x00\x01\x00\x00\x00\x00\xe7.\x00\x00\x01\x00\x00\x00\x00\x04\x04\x01\x00\x00\x00\x00\xe7\x03\x00\x00\x88\x13\x00\x00\x90\x01\x00\x00\x0f\'\x00\x00\x0f\'\x00\x00\x0f\'\x00\x00\n\x00\x00\x00}\x00\x00\x00\x00\x00\x01\x01\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\xa0\x00\x00\x00\x00\xbc\x96\x98J\x00\x00\x00@\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x01\x00\x00`KL\x00\x14\x00\x00\x00B8FA881B79F41C0F_##\x00\x00\x00\x14\x00\x00\x0085F89A39568DD08B_##\x00\x01\x00\x00\x00\x00`KL\x00\x01\x00\x00\x00\x00\x04\x00\x01\x00\x00\x00\x00\xe7\x03\x00\x00\x88\x13\x00\x00b\x00\x00\x00\x0f\'\x00\x00\x0f\'\x00\x00\x0f\'\x00\x00\x0f\'\x00\x00\x0f\'\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x0f\'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x12\x01\x00\x00_KL\x00\x14\x00\x00\x004BF61216E72F555D_##\x00\x00\x00\x14\x00\x00\x00EA1631C678E20D11_##\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x12\x00\x00\x00starguardcard.png\x00\x04\x16\x01\x00\x00\x00\x00\xe7\x03\x00\x00\x88\x13\x00\x002\x00\x00\x00\xfa\x00\x00\x00d\x00\x00\x00d\x00\x00\x00\n\x00\x00\x00\x14\x00\x00\x00\x00\x00\x01\x01\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x80?\x00\x00\x80A\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00P\x01\x00\x00@\x85:\xe1\\\x12\x00\x00@\xeb<\r\xa5\x12\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x01\x00\x00\x05^\x0c\x00\x14\x00\x00\x00DEC1050D07839DB7_##\x00\x00\x00\x14\x00\x00\x00F620F03B6DE88773_##\x00\x01\x00\x00\x00\x00\xfa\x97\x04\x00\x01\x00\x00\x00\x00\x04\n\x01\x00\x00\x00\x00\xe7\x03\x00\x00\x88\x13\x00\x00 \x01\x00\x00\x0f\'\x00\x00\x0f\'\x00\x00\x0f\'\x00\x00\xa4\x04\x00\x00 \x01\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x05\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x80@\x00\x00\xd2B\x00\x00\x80?\x00\x00\x00\x00\x00\x00\xe5\xa4\x96\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe5\x85\x8d\xe7\x96\xab\xe6\x9a\xb4\xe5\x87\xbb\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe9\x99\x90\xe5\x88\xb6\xe6\x9c\x80\xe5\xa4\xa7\xe4\xbc\xa4\xe5\xae\xb3\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe5\x85\x8d\xe7\x96\xab\xe8\x87\xb4\xe5\x91\xbd\xe4\xbc\xa4\xe5\xae\xb3\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe6\x94\xb9\xe5\x8f\x98\xe6\x8a\x80\xe8\x83\xbd"/>\n\t\t\t\t\t<uint name="\xe7\xa6\x81\xe7\x94\xa8\xe6\x8a\x80\xe8\x83\xbd"/>\n\t\t\t\t\t<uint name="\xe6\x94\xb9\xe5\x8f\x98\xe6\x9a\xb4\xe5\x87\xbb\xe4\xbc\xa4\xe5\xae\xb3\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe5\x9b\x9e\xe5\xa4\x8d\xe8\x83\xbd\xe9\x87\x8f\xe5\x80\xbc"/>\n\t\t\t\t\t<uint name="\xe6\x94\xb9\xe5\x8f\x98\xe6\x8a\xa4\xe7\x94\xb2\xe7\xa9\xbf\xe9\x80\x8f\xe7\x8e\x87"/>\n\t\t\t\t\t<uint name="\xe6\x94\xb9\xe5\x8f\x98\xe6\xb3\x95\xe6\x9c\xaf\xe7\xa9\xbf\xe9\x80\x8f\xe7\x8e\x87"/>\n\t\t\t\t\t<uint name="\xe6\x99\xae\xe6\x94\xbb\xe5\xb8\xa6\xe6\xb3\x95\xe6\x9c\xaf\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe5\xa2\x9e\xe5\x8a\xa0\xe6\xb3\x95\xe6\x9c\xaf\xe5\xbc\xba\xe5\xba\xa6\xe7\x8e\x87"/>\n\t\t\t\t\t<uint name="\xe6\xb3\x95\xe6\x9c\xaf\xe5\xbc\xba\xe5\xba\xa6\xe5\xa2\x9e\xe7\x9b\x8a\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe5\x9b\x9e\xe5\xa4\x8d\xe5\xa2\x9e\xe7\x9b\x8a\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe8\x84\xb1\xe7\xa6\xbb\xe6\x88\x98\xe6\x96\x97\xe6\x8f\x90\xe9\x80\x9f\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe6\x8a\xa4\xe7\x9b\xbe\xe5\x85\x8d\xe7\x96\xab\xe6\x8e\xa7\xe5\x88\xb6"/>\n\t\t\t\t\t<uint name="\xe6\x8a\xa4\xe7\x94\xb2\xe5\x87\x8f\xe4\xbc\xa4\xe7\x8e\x87"/>\n\t\t\t\t\t<uint name="\xe7\x94\x9f\xe5\x91\xbd\xe4\xbd\x8e\xe6\x97\xb6\xe9\xa2\x9d\xe5\xa4\x96\xe4\xbc\xa4\xe5\xae\xb3"/>\n\t\t\t\t\t<uint name="\xe8\x87\xb4\xe7\x9b\xb2\xef\xbc\x88\xe7\xa6\x81\xe6\xad\xa2\xe4\xbd\xbf\xe7\x94\xa8\xef\xbc\x89"/>\n\t\t\t\t\t<uint name="\xe7\xa7\xbb\xe9\x99\xa4\xe6\x8a\x80\xe8\x83\xbd\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe5\x87\xbb\xe6\x9d\x80\xe9\x87\x91\xe5\xb8\x81\xe5\x8a\xa0\xe6\x88\x90\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe6\x8a\x80\xe8\x83\xbd\xe9\xa2\x9d\xe5\xa4\x96\xe4\xbc\xa4\xe5\xae\xb3\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe6\x94\xb9\xe5\x8f\x98\xe8\xa2\xab\xe5\x8a\xa8\xe6\x8a\x80\xe8\x83\xbd\xe5\x8f\x82\xe6\x95\xb0"/>\n\t\t\t\t\t<uint name="\xe6\x94\xb9\xe5\x8f\x98\xe7\x8b\x82\xe6\x84\x8f\xe5\x80\xbc"/>\n\t\t\t\t\t<uint name="\xe7\x8e\xb0\xe5\xbd\xa2\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe5\xa2\x9e\xe5\x8a\xa0\xe8\x83\xbd\xe9\x87\x8f\xe5\x8d\xe7\xba\xbf\xe5\x8e\x8b\xe5\x8a\x9b\xef\xbc\x9b\\n\\n\xe2\x80\xa6\xe2\x80\xa6\\n\\n\xe4\xba\xba\xe7\xb1\xbb\xe7\x9a\x84\xe5\xbc\xba\xe8\x80\x85\xe4\xbb\xac\xe7\xbb\x93\xe6\x9d\x9f\xe4\xba\x86\xe5\x90\x84\xe8\x87\xaa\xe4\xb8\xba\xe6\x88\x98\xe7\x9a\x84\xe6\x97\xa5\xe5\xad\x90\xef\xbc\x8c\xe4\xbb\x96\xe4\xbb\xac\xe8\x81\x9a\xe9\x9b\x86\xe5\x9c\xa8\xe8\x90\xa8\xe5\xb0\xbc\xe7\x9a\x84\xe9\xba\xbe\xe4\xb8\x8b\xef\xbc\x8c\xe5\xb0\x86\xe4\xb8\x80\xe8\x82\xa1\xe8\x82\xa1\xe5\xbe\xae\xe5\xb0\x8f\xe7\x9a\x84\xe5\x8a\x9b\xe9\x87\x8f\xef\xbc\x8c\xe8\x81\x9a\xe5\x90\x88\xe6\x88\x90\xe6\x8e\xa8\xe5\x8a\xa8\xe5\x8e\x86\xe5\x8f\xb2\xe7\x9a\x84\xe6\xb4\xaa\xe6\xb5\x81\xe3\x80\x82\xe5\x9c\xa8\xe8\xbf\x99\xe8\x82\xa1\xe6\xb4\xaa\xe6\xb5\x81\xe9\x9d\xa2\xe5\x89\x8d\xef\xbc\x8c\xe5\xbc\xba\xe5\xa4\xa7\xe7\x9a\x84\xe6\x81\xb6\xe9\xad\x94\xe5\x8f\xaa\xe8\x83\xbd\xe9\x80\x80\xe5\xae\x88\xe6\xb7\xb1\xe6\xb8\x8a\xef\xbc\x8c\xe7\x8b\x82\xe9\x87\x8e\xe7\x9a\x84\xe5\x85\xbd\xe7\xbe\xa4\xe5\xad\xa6\xe4\xbc\x9a\xe4\xba\x86\xe8\x87\xaa\xe6\x88\x91\xe6\x94\xb6\xe6\x95\x9b\xef\xbc\x8c\xe5\xb0\xb1\xe8\xbf\x9e\xe5\x9c\xa3\xe6\xae\xbf\xe7\x9a\x84\xe7\xa5\x9e\xe7\xa5\x87\xe4\xbb\xac\xe4\xb9\x9f\xe4\xb8\x8d\xe6\x95\xa2\xe7\x9b\xb4\xe6\x8e\xa0\xe9\x94\x8b\xe8\x8a\x92\xe3\x80\x82\xe4\xbd\x86\xe8\x90\xa8\xe5\xb0\xbc\xe5\xb9\xb6\xe6\xb2\xa1\xe6\x9c\x89\xe8\xa2\xab\xe8\x87\xaa\xe5\xb7\xb1\xe7\x9a\x84\xe4\xbc\x9f\xe5\xa4\xa7\xe5\x8a\x9f\xe7\xbb\xa9\xe5\x86\xb2\xe6\x98\x8f\xe5\xa4\xb4\xe8\x84\x91\xef\xbc\x8c\xe4\xbb\x96\xe6\x97\xb6\xe5\x88\xbb\xe4\xbf\x9d\xe6\x8c\x81\xe7\x9d\x80\xe8\xad\xa6\xe6\x83\x95\xef\xbc\x8c\xe5\x8f\xaa\xe8\xa6\x81\xe6\x88\x98\xe6\x96\x97\xe7\x9a\x84\xe5\x8f\xb7\xe8\xa7\x92\xe5\x90\xb9\xe5\x93\x8d\xef\xbc\x8c\xe4\xbb\x96\xe5\xb0\xb1\xe4\xbc\x9a\xe5\x86\x8d\xe6\xac\xa1\xe6\x8c\xba\xe5\x89\x91\xe8\x80\x8c\xe4\xb8\x8a\xe3\x80\x82\\n\\n\xe2\x80\x9c\xe5\x90\xbe\xe6\x89\xa7\xe5\x90\xbe\xe5\x89\x91\xef\xbc\x8c\xe6\x96\xa9\xe5\xb0\xbd\xe5\xa5\xb8\xe9\x82\xaa\xef\xbc\x81\xe2\x80\x9d\r\n0588A320CABA3789_## = \xe7\x81\xb5\xe7\x81\xb5\xe4\xb8\xba\xe4\xbb\x80\xe4\xb9\x88\xe6\x98\xaf\xe7\x88\x86\xe7\x82\xb8\xe5\xa4\xb4\xef\xbc\x9f\r\n0590EDDF3CC30F2A_## = \xe5\xb9\xb4\xe8\xbd\xbb\xe4\xba\xba\xef\xbc\x8c\xe4\xbd\xa0\xe7\x9a\x84\xe8\xaf\x9a\xe6\x84\x8f\xe6\x89\x93\xe5\x8a\xa8\xe4\xba\x86\xe6\x88\x91\\n\xe5\xa6\x82\xe6\x9e\x9c\xe4\xbd\xa0\xe4\xb8\x8d\xe4\xbb\x8b\xe6\x84\x8f\xe5\x92\x8c\xe6\x88\x91\xe4\xb8\x80\xe8\xb5\xb7\\n\xe8\xa1\x8c\xe4\xbe\xa0\xe6\xad\xa3\xe4\xb9\x89\xef\xbc\x8c\xe9\x99\xa4\xe6\x81\xb6\xe6\x89\xac\xe5\x96\x84\\n\xe5\x88\x9a\xe5\xa5\xbd\xe6\x88\x91\xe7\x8e\xb0\xe5\x9c\xa8\xe7\xbc\xba\xe4\xb8\x80\xe4\xb8\xaa\xe5\x8a\xa9\xe7\x90\x86\\n\xe4\xbb\x8a\xe5\x90\x8e\xe6\x88\x91\xe4\xbb\xac\xe5\xb0\xb1\xe6\x98\xaf\xe6\x97\xa0\xe6\x95\x8c\xe7\x9a\x84\xe9\x9c\xb9\xe9\x9b\xb3\xe7\xbb\x84\xe5\x90\x88\xef\xbc\x81\r\n0592D198A67E021F_## = <color=#ffd200>\xe8\xa7\xa3\xe9\x94\x81\xe6\x9d\xa1\xe4\xbb\xb6</color>\xef\xbc\x9a\xe4\xb8\x8e<color=#ffd200>{0}</color>\xe8\xbe\xbe\xe5\x88\xb0<color=#ffd200>\xe7\xbe\x81\xe7\xbb\x8a\xe9\x98\xb6\xe6\xae\xb52 \xe7\x9b\xb8\xe8\xaf\x86</color>\r\n05A181D7672725DC_## = \xe6\xb4\x9b\xe9\x87\x8c\xe6\x98\x82\r\n05A9BBD41D0A9179_## = \xe2\x80\x9c\xe4\xb9\x9d\xe5\xa4\xa9\xe4\xb9\x8b\xe4\xb8\x8a\xef\xbc\x8c\xe7\xa5\x9e\xe5\xba\xa7\xe4\xb9\x8b\xe6\x97\x81\xef\xbc\x8c\xe5\x85\xad\xe7\xbf\xbc\xe8\x88\x9e\xe5\x8a\xa8\xef\xbc\x8c\xe4\xbb\xa5\xe7\xbf\xb1\xe4\xbb\xa5\xe7\xbf\x94\xe3\x80\x82\xe2\x80\x9d\\n\\n\xe8\xb8\xba\xe6\x9c\xac\xe7\x89\xa9\xe4\xbd\x93\xe6\x9c\x9d\xe5\x90\x91"/>\n\t\t\t\t\t<uint name="\xe6\x9c\xac\xe7\x89\xa9\xe4\xbd\x93\xe6\x9c\x9d\xe5\x90\x91\xe5\xae\x83"/>\n\t\t\t\t\t<uint name="\xe4\xbd\x9c\xe4\xb8\xba\xe6\x97\x8b\xe8\xbd\xac"/>\n\t\t\t\t\t<uint name=""/>\n\t\t\t\t\t<uint name=""/>\n\t\t\t\t\t<uint name=""/>\n\t\t\t\t\t<uint name=""/>\n\t\t\t\t</Enum>\n\t\t\t\t<bool name="modifyDirection" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bRotation" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="yRotation" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<Vector3i name="direction" x="0" y="0" z="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bUseRecordDir" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bChangeMaterialWithParent" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<TemplateObject name="materialParentActorId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="modifyScaling" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<Vector3 name="scaling" x="1.000" y="1.000" z="1.000" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="enableLayer"head145.png\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00/\x00\x00\x00\x0f\x00\x00\x00\x06\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x15\xf6\x99\x00\x0c\x00\x00\x00vp12003.png\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00:\x00\x00\x00\x0f\x00\x00\x00\x07\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x16\xf6\x99\x00\x0c\x00\x00\x00vp10042.png\x00\x0c\x00\x00\x00vp90005.png\x00\x01\x00\x00\x00\x00X\x00\x00\x00\x0f\x00\x00\x00\x08\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x17\xf6\x99\x00\x1b\x00\x00\x00vp-random-hero-piece_2.png\x00\x1b\x00\x00\x00vp-random-skin-piece_2.png\x00\x01\x00\x00\x00\x00I\x00\x00\x00\x0f\x00\x00\x00\t\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x18\xf6\x99\x00\x0c\x00\x00\x00vp12003.png\x00\x1b\x00\x00\x00vp-random-hero-piece_2.png\x00\x01\x00\x00\x00\x00O\x00\x00\x00\x0f\x00\x00\x00\n\x00\x00\x00\xab\x9e\x98\x00\x1b\x00\x00\x00vp-random-hero-piece_2.png\x00\x19\xf6\x99\x00\x12\x00\x00\x00return_js_new.png\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00I\x00\x00\x00\x0f\x00\x00\x00\x0b\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x1a\xf6\x99\x00\x1b\x00\x00\x00vp-random-skin-piece_2.png\x00\x0c\x00\x00\x00vp90005.png\x00\x01\x00\x00\x00\x00/\x00\x00\x00\x0f\x00\x00\x00\x0c\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x1b\xf6\x99\x00\x0c\x00\x00\x00vp90005.png\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00/\x00\x00\x00\x0f\x00\x00\x00\r\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x1c\xf6\x99\x00\x0c\x00\x00\x00vp90007.png\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00;\x00\x00\x00\x0f\x00\x00\x00\x0e\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x1d\xf6\x99\x00\x0c\x00\x00\x00vp10106.png\x00\r\x00\x00\x00vp120100.png\x00\x01\x00\x00\x00\x00>\x00\x00\x00\x0f\x00\x00\x00\x0f\x00\x00\x00\xac\x9e\x98\x00\x0c\x00\x00\x00vp90005.png\x00\x1e\xf6\x99\x00\x10\x00\x00\x00valorpass03.png\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00/\x00\x00\x00\x0f\x00\x00\x00\x10\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x1f\xf6\x99\x00\x0c\x00\x00\x00vp12007.png\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00/\x00\x00\x00\x0f\x00\x00\x00\x11\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00 \xf6\x99\x00\x0c\x00\x00\x00vp11029.png\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00;\x00\x00\x00\x0f\x00\x00\x00\x12\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00!\xf6\x99\x00\r\x00\x00\x00vp120100.png\x00\x0c\x00\x00\x00vp90005.png\x00\x01\x00\x00\x00\x00;\x00\x00\x00\x0f\x00\x00\x00\x13\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00"\xf6\x99\x00\x0c\x00\x00\x00vp12003.png\x00\r\x00\x00\x00vp120100.png\x00\x01\x00\x00\x00\x00Q\x00\x00\x00\x0f\x00\x00\x00\x14\x00\x00\x00\xad\x9e\x98\x00\x0c\x00\x00\x00vp90007.png\x00#\xf6\x99\x00\x14\x00\x00\x00level20skin_big.png\x00\x01\x00\x00\x00\x00\x10\x00\x00\x00level20skin.png\x00;\x00\x00\x00\x0f\x00\x00\x00\x15\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\xe7\x8e\x84\xe7\xad\x96\xe8\xa2\xab\xe5\x8a\xa8\x00\x16\x00\x00\x00\xe5\x87\xbb\xe6\x9d\x80\xe6\x88\x96\xe5\x8a\xa9\xe6\x94\xbb\xe8\x8b\xb1\xe9\x9b\x84\x007\x00\x00\x00Prefab_Characters/Prefab_Hero/195_BaiLiXuanCe/skill/P2\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x04\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x07\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\xbe\x00\x00\x00(<\x00\x00\x00\x00\x00\x00\x00\x03\x00\x00\x00\x19\x00\x00\x00\xe5\x8f\xb6\xe5\xa8\x9c\xe5\xad\xa6\xe4\xb9\xa0\xe5\xa4\xa7\xe6\x8b\x9b\xe8\xa2\xab\xe5\x8a\xa8\x00\x01\x00\x00\x00\x004\x00\x00\x00Prefab_Characters/Prefab_Hero/154_HuaMuLan/skill/P1\x00\x01\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\xce\x00\x00\x00%\xd5\x01\x00\xd0\x07\x00\x00\x00\x00\x00\x00\x00\x11\x00\x00\x00[EX]\xe7\x99\xbd\xe8\xb5\xb7\xe8\xa2\xab\xe5\x8a\xa8\x00\x13\x00\x00\x00\xe5\x8f\x97\xe5\x87\xbb\xe6\x9c\x89\xe5\x87\xa0\xe7\x8e\x87\xe8\xbd\xac\x00:\x00\x00\x00Prefab_Characters/Prefab_Hero/120_BaiQi/skill/extend/exP1\x00\x02\x00\x00\x00\x10\'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x01\xbf\x00\x00\x00\x98:\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x13\x00\x00\x00\xe7\xba\xb3\xe5\x85\x8b\xe7\xbd\x97\xe6\x96\xaf\xe8\xa2\xab\xe5\x8a\xa8\x00\x01\x00\x00\x00\x00;\x00\x00\x00Prefab_Characters/Prefab_Hero/150_HanXin/skill/extend/exP2\x00\x08\x00\x00\x00\xa0\x0f\x00\x00\x14\x00\x00\x00\xf4\x01\x00\x00\x8c\x06\x17\x00\x98:\x00\x00\x0c\x00\x00\x00\x0f\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x01\x12\x01\x00\x00>A\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00U\x00\x00\x00\xef\xbc\x8810v10\xef\xbc\x89\xe7\x8c\xb4\xe5\xad\x90\xe6\xaf\x8f\xe6\xac\xa1\xe9\x87\x8a\xe6\x94\xbe\xe6\x8a\x80\xe8\x83\xbd\xe7\x9a\x84\xe6\x97\xb6\xe5\x80\x99\xe5\xb0\x86\xe4\xbc\x9a\xe8\x8e\xb7\xe5\xbe\x97\xe4\xb8\x80\xe4\xb8\xaa\xe6\x8a\xa4\xe7\x9b\xbe\xef\xbc\x8c\xe5\x8f\xaf\xe5\x8f\xa0\xe5\x8a\xa05\xe6\xac\xa1\x00\x12\x00\x00\x00\xe6\x82\x9f\xe7\xa9\xba[EX]\xe8\xa2\xab\xe5\x8a\xa81\x00;\x00\x00\x00Prefab_Characters/Prefab_Hero/167_WuKong/skill/extend/exP1\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0c\x00\x00\x00\x0e\x00\x00\x00\x00\x00\x00\x00e="" r="0.517" g="1.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Event eventName="CameraShakeDuration" time="2.000" length="2.000" isDuration="true">\n\t\t\t\t<bool name="useMainCamera" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<TemplateObject name="targetId" objectName="None" id="-1" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<Vector3 name="shakeRange" x="0.500" y="0.500" z="0.500" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="filter_self" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="filter_target" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="filter_enemy" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="filter_allies" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="useAccumOffset" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="cosDecay" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<float name="cosDecayFactor" v\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00M\x00\x00\x00\x1f\xb2\x01\x00%\x00\x00\x00Play_SunShangXiang_VO_TiaoXin_Skin13\x00i+\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x05\x00-\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00J\x00\x00\x00)\xb2\x01\x00"\x00\x00\x00Play_sunshangxiang_tiaoxin_Skin14\x00j+\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x05\x00-\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00@\x00\x00\x00\x85\xb5\x01\x00\x18\x00\x00\x00Play_GongShuBan_TiaoXin\x00\xc0+\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x05\x00-\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00F\x00\x00\x00\x99\xb5\x01\x00\x1e\x00\x00\x00Play_GongShuBan_TiaoXin_Skin2\x00\xc2+\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x05\x00-\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00F\x00\x00\x00\xb7\xb5\x01\x00\x1e\x00\x00\x00Play_GongShuBan_TiaoXin_Skin5\x00\xc5+\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x05\x00-\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00F\x00\x00\x00\xc1\xb5\x01\x00\x1e\x00\x00\x00Play_GongShuBan_TiaoXin_Skin6\x00\xc6+\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x05\x00-\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00@\x00\x00\x00m\xb9\x01\x00\x18\x00\x00\x00Play_ZhuangZhou_TiaoXin\x00$,\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x05\x00-\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00=\x00\x00\x00U\xbd\x01\x00\x15\x00\x00\x00Play_LiuShan_TiaoXin\x00\x88,\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x05\x00-\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00?\x00\x00\x00=\xc1\x01\x00\x17\x00\x00\x00Play_GaoJianLi_TiaoXin\x00\xec,\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x05\x00-\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00E\x00\x00\x00Q\xc1\x01\x00\x1d\x00\x00\x00Play_GaoJianLi_TiaoXin_Skin2\x00\xee,\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x05\x00-\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00E\x00\x00\x00[\xc1\x01\x00\x1d\x00\x00\x00Play_GaoJianLi_TiaoXin_Skin3\x00\xef,\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x05\x00-\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00<\x00\x00\x00%\xc5\x01\x00\x14\x00\x00\x00Play_JingKe_TiaoXin\x00P-\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x05\x00-\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00B\x00\x00\x00M\xc5\x01\x00\x1a\x00\x00\x00Play_JingKe_TiaoXin_Skin4\x00T-\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x05\x00-\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00B\x00\x00\x00W\xc5\x01\x00\x1a\x00\x00\x00Play_JingKe_TiaoXin_Skin5\x00U-\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x05\x00-\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00C\x00\x00\x00o\xc6\x01\x00\x1b\x00\x00\x00Plname="bInverse" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="groupActorType" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="groupRadius" value="10000" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bFilterInTeam" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="teamHeroID" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bFilterDiffTeam" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="diffTeamHeroID" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bFilterMonsterType" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="monsterTypeMask" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="soldierTypeMask" value="0" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="SetBehaviourModeTick0" eventType="SetBehaviourModeTick" guid="53e062a5-ebd1-4b49-83fe-4b2026e48ae4" enabled="true" refParamName="" useRefParam="false" r="0.000" g="1.000" b="0.283" exe\t\t\t<Enum name="hitPoint" value="0" refParamName="" useRefParam="false">\n\t\t\t\t\t<uint name="\xe8\x83\xb8\xe9\x83\xa8"/>\n\t\t\t\t\t<uint name="\xe5\xa4\xb4\xe9\x83\xa8"/>\n\t\t\t\t</Enum>\n\t\t\t\t<Enum name="MoveType" value="2" refParamName="" useRefParam="false">\n\t\t\t\t\t<uint name="\xe6\x8c\x87\xe5\xae\x9a\xe7\x9b\xae\xe6\xa0\x87"/>\n\t\t\t\t\t<uint name="\xe6\x8c\x87\xe5\xae\x9a\xe4\xbd\x8d\xe7\xbd\xae"/>\n\t\t\t\t\t<uint name="\xe6\x8c\x87\xe5\xae\x9a\xe6\x9c\x9d\xe5\x90\x91"/>\n\t\t\t\t\t<uint name="\xe7\x9b\xae\xe6\xa0\x87\xe4\xbd\x8d\xe7\xbd\xae"/>\n\t\t\t\t</Enum>\n\t\t\t\t<bool name="bChargingEffect" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="chargingDistance" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="distance" value="10000" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bResetMoveDistance" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="minSpeed" value="-1" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="velocity" value="12000" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="groundOffset" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bIgnoreHeight" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="acceleration"v1f\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.String8\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Organ/Tower/skill1_red\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x007\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xd0\x00\x00\x00\x02\x00\x00\x00\x7f\x00\x00\x00\x06\x00\x00\x00v1m\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.String?\x00\x00\x00\x05\x00\x00\x00Vprefab_characters/prefab_organ/tower/skill1_bullet_red\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x001\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xca\x00\x00\x00\x02\x00\x00\x00y\x00\x00\x00\x06\x00\x00\x00v1g\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.String9\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Organ/Tower/makeDamage2\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00*\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xc3\x00\x00\x00\x02\x00\x00\x00r\x00\x00\x00\x06\x00\x00\x00v1`\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.String2\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Organ/Tower/A1E2\x04\x00\x00\x00\x04\x00er/New_BlueTower/skill/New_BlueTower_makeDamage\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00L\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xe5\x00\x00\x00\x02\x00\x00\x00\x94\x00\x00\x00\x06\x00\x00\x00v1\x82\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringT\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Organ/Tower/New_BlueTower/skill/New_BlueTower_A1E1\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00\x99\x01\x00\x00\x0c\x00\x00\x00skillIDsw\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCusb\x00\x00\x00\x08\x00\x00\x00TypeSystem.Collections.Generic.List`1[AssetRefAnalyser.Pair`2[System.UInt32,System.Int32]]\x04\x00\x00\x00\x0e\x01\x00\x00\x01\x00\x00\x00\x06\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.UInt32,System.Int32]\x04\x00\x00\x00\x9f\x00\x00\x00\x02\x00\x00\x00N\x00\x00\x00\x06\x00\x00\x00v1<\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.UInt32\x0e\x00\x00\x00\x05\x00\x00\x00V75001\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00\xad\x03\x00\x00\x11\x00\x00\x00skillCombinesw\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCusb\x00\x00\x00\x08\x00\x00\x00TypeSystem.Collections.Generic.List`1[AssetRefAnalyser.Pair`2[System.UInt32,System.Int32]]\x04\x00\x00\x00\x1d\x03\x00\x00\x03\x00\x00\x00\x07\x01\x00\x01\x00\x00\x00\x00\x00\r\x00\x00\x00\xe5\xa4\xa7\xe7\xa5\x9e\xe5\x85\xb3\xe5\x8d\xa1\x00\x15\x00\x00\x00Tutorial_BGod_Design\x00\x17\x00\x00\x00ART_5V5_01_High_Artist\x00\x0c\x00\x00\x00PVP_5V5_Nav\x00\x04\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00~\x02\x00\x00z\x02\x00\x00{\x02\x00\x00\x7f\x02\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00t\x02\x00\x00w\x02\x00\x00x\x02\x00\x00\x80\x02\x00\x00\x81\x02\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x02\x00\x00\x007\x08\x00\x00\x00\x00\x00\x00\x00\x00\x00\x008\x08\x00\x00\x00\x00\x00\x00e\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x01\x00\x00\x00\x01\x00\x00\x00\x01\x00\x00\x00X\x02\x00\x00X\x02\x00\x00X\x02\x00\x00X\x02\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x0c\x00\x00\x00pvp_5_small\x00\r\x00\x00\x00pvp_5_detail\x00\n\x00\x00\x00pvp_5_big\x00g\x00\x00\x00g\x00\x00\x00g\x00\x00\x00g\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\xdd\x07\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x01\x00\x00\x00\x02\x00\x00\x00\x98:\x00\x00\x00\x00\x00\x00\x0f\x00\x00\x00Play_PVP_Music\x00\x0f\x00\x00\x00Stop_PVP_Music\x00\x01\x00\x00\x00\x00\n\x00\x00\x00Music_PVP\x00\x02\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x90_\x01\x00\x95_\x01\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\xd8\x02\x00\x00e\x00\x00\x00\x01\x00\x00\x00\x01\x01\x00\x00\x00\x00\x00\x10\x00\x00\x00\xe5\x8f\xac\xe5\x94\xa4\xe5\xb8\x88\xe6\x88\x98\xe5\x9c\xba\x00\x15\x00\x00\x00PVE_1_1_logic_Design\x00\x18\x00\x00\x00ART_PJGC_02_High_Artist\x00\x01\x00\x00\x00\x00\x05\x00\x00\x00\n\x00\x00\x00Img_Story\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x03\x00\x00\x00\x00\x03\x00\x00\x00\xf3\x03\x00\x00\xf4\x03\x00\x00\xf5\x03\x00\x00Q\xc3\x00\x00\x00\x00\x00\x00f\x00\x00\x00\x05M\x04\x00\x00\x05\xb1\x04\x00\x00\x05\x15\x05\x00\x00\x05{\x05\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x05\x00\x00\x00\t\x00\x00\x00\r\x00\x00\x00F\x05\x00\x00\xe7\x06\x00\x00\x88\x08\x00\x00\x9e\t\x00\x00\x84\x03\x00\x00\x9a\x04\x00\x00\xb0\x05\x00\x00i\x06\x00\x00\x00\x08\x00\x00\x00PVE_1_3\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xfa*\x00\x00\x00\x00\x00\x00\xc9\x00\x00\x00\x01\x00\x00\x00\x05\x00\x00\x00\x01\x00\x00\x00o\x00\x00\x00y\x00\x00\x00\x83\x00\x00\x00\x8d\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00 N\x00\x00\x00\x00\x00\x00\x0ee\x00\x01\x00\x00\x00\x00E\x00\x00\x00f\x82\x17\x00\x19\x00\x00\x00Play_Yena_VOX_Come_Skin7\x00/<\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x05\x00\x00\x00Come\x00\x01\x00\x00\x00\x00@\x00\x00\x00\xba\xa6\x17\x00\x14\x00\x00\x00Play_LuoBin_VO_Come\x00\x8c<\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x05\x00\x00\x00Come\x00\x01\x00\x00\x00\x00D\x00\x00\x00\xca\xcd\x17\x00\x18\x00\x00\x00Play_ZhangLiang_VO_Come\x00\xf0<\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x05\x00\x00\x00Come\x00\x01\x00\x00\x00\x00J\x00\x00\x00\xf6\xce\x17\x00\x1e\x00\x00\x00Play_ZhangLiang_VO_Come_Skin3\x00\xf3<\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x05\x00\x00\x00Come\x00\x01\x00\x00\x00\x00J\x00\x00\x00Z\xcf\x17\x00\x1e\x00\x00\x00Play_ZhangLiang_VO_Come_Skin4\x00\xf4<\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x05\x00\x00\x00Come\x00\x01\x00\x00\x00\x00A\x00\x00\x00\xda\xf4\x17\x00\x15\x00\x00\x00Play_BuZhiHuoWu_Show\x00T=\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x05\x00\x00\x00Come\x00\x01\x00\x00\x00\x00G\x00\x00\x00\x06\xf6\x17\x00\x1b\x00\x00\x00Play_BuZhiHuoWu_Show_Skin3\x00W=\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x05\x00\x00\x00Come\x00\x01\x00\x00\x00\x00G\x00\x00\x00j\xf6\x17\x00\x1b\x00\x00\x00Play_BuZhiHuoWu_Show_Skin4\x00X=\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x05\x00\x00\x00Come\x00\x01\x00\x00\x00\x00G\x00\x00\x00\xce\xf6\x17\x00\x1b\x00\x00\x00Play_BuZhiHuoWu_Show_Skin5\x00Y=\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x05\x00\x00\x00Come\x00\x01\x00\x00\x00\x00G\x00\x00\x002\xf7\x17\x00\x1b\x00\x00\x00Play_BuZhiHuoWu_Show_Skin6\x00Z=\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x05\x00\x00\x00Come\x00\x01\x00\x00\x00\x00)\x00\x00\x00\xea\x1b\x18\x00\x01\x00\x00\x00\x00\xb8=\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00)\x00\x00\x00\nj\x18\x00\x01\x00\x00\x00\x00\x80>\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00B\x00\x00\x00*\xb8\x18\x00\x16\x00\x00\x00Play_Nakelulu_VO_Come\x00H?\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x05\x00\x00\x00Come\x00\x01\x00\x00\x00\x00H\x00\x00\x00V\xb9\x18\x00\x1c\x00\x00\x00Play_Nakelulu_VO_Come_Skin3\x00K?\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x05\x00\x00\x00Come\x00\x01\x00\x00\x00\x00H\x00\x00\x00:\xdf\x18\x00\x1c\x00\x00\x00Play_163_JuYouJing_VOX_Come\x00\xac?\x00\x01\x00\x00\x00\x00\x00?\x00\x00\x00Prefab_Skill_Effects/Level_Effects/AutoChess_Effects/ChessDrop\x00\x00\x00\x80?\x01\x00\x00\x00\x00\xb8\x0b\x00\x00\x00\x00\x00\x00\xcd\xcc\xcc=\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00MSES\x07\x00\x00\x00\x17\x00\x00\x00\x0f\x00\x00\x00aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00UTF-8\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x005d388e873657b33c203ea1a6adbbd555\x00\x00\x00\x00\x8c\x00\x00\x00\x00\x00\x00\x00\x13\x00\x00\x00\x01\x00\x00\x00\x05\x00\x00\x001131\x00\x02\x00\x00\x00P\x00\x13\x00\x00\x00\x02\x00\x00\x00\x05\x00\x00\x001132\x00\x02\x00\x00\x00B\x00\x12\x00\x00\x00\x03\x00\x00\x00\x04\x00\x00\x00901\x00\x02\x00\x00\x00C\x00\x12\x00\x00\x00\x04\x00\x00\x00\x04\x00\x00\x00902\x00\x02\x00\x00\x00D\x00\x13\x00\x00\x00\x05\x00\x00\x00\x05\x00\x00\x001130\x00\x02\x00\x00\x00E\x00\x13\x00\x00\x00\x06\x00\x00\x00\x05\x00\x00\x001133\x00\x02\x00\x00\x00F\x00\x13\x00\x00\x00\x07\x00\x00\x00\x05\x00\x00\x001134\x00\x02\x00\x00\x00G\x00\x13\x00\x00\x00\x08\x00\x00\x00\x05\x00\x00\x001135\x00\x02\x00\x00\x00H\x00\x13\x00\x00\x00\t\x00\x00\x00\x05\x00\x00\x001136\x00\x02\x00\x00\x00I\x00\x13\x00\x00\x00\n\x00\x00\x00\x05\x00\x00\x001137\x00\x02\x00\x00\x00J\x00\x13\x00\x00\x00\x0b\x00\x00\x00\x05\x00\x00\x001138\x00\x02\x00\x00\x00K\x00\x13\x00\x00\x00\x0c\x00\x00\x00\x05\x00\x00\x001139\x00\x02\x00\x00\x00L\x00\x13\x00\x00\x00\r\x00\x00\x00\x05\x00\x00\x001180\x00\x02\x00\x00\x00M\x00\x13\x00\x00\x00\x0e\x00\x00\x00\x05\x00\x00\x001181\x00\x02\x00\x00\x00N\x00\x13\x00\x00\x00\x0f\x00\x00\x00\x05\x00\x00\x001183\x00\x02\x00\x00\x00O\x00MSES\x07\x00\x00\x00\x82\x01\x00\x00a\x00\x00\x00aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00UTF-8\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00e7c2b766e9bca08f64db4f0b283f3ce4\x00\x00\x00\x00\x8c\x00\x00\x00\x00\x00\x00\x00\xd6\x00\x00\x00i\x00\x00\x00\x14\x00\x00\x0096C81CC5CA834D6C_##\x00\x1f\x00\x00\x00WrapperAI/Hero/HeroAutoChessAI\x00\xa0(\x00\x00\x00\x00\x00\x00LO\x00\x00\x00\x00\x00\x00\x02\x00\x01\x00\x02\x00\x00\x01\x00\x00\x00\x01\x00\x00\x00\x01\x00\x00\x00\x01\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00$\x00\x00\x00Actions/SysEvent/PVP_AutoChess/Born\x00\x01\x00\x00\x00\x00)\x00\x00\x00Actions/SysEvent/PVP_AutoChess/Dead_Born\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xfa\x00\x00\x00j\x00\x00\x00\x14\x00\x00\x000D17FEB38CC06\x00\x00\x00\x04\x00\x00\x00&\x01\x00\x00\x12\x00\x00\x00iCollisionSize&\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom\x11\x00\x00\x00\x08\x00\x00\x00TypeVInt3\x04\x00\x00\x00\xe6\x00\x00\x00\x03\x00\x00\x00J\x00\x00\x00\x05\x00\x00\x00x9\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\x0c\x00\x00\x00\x05\x00\x00\x00V500\x04\x00\x00\x00\x04\x00\x00\x00J\x00\x00\x00\x05\x00\x00\x00y9\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\x0c\x00\x00\x00\x05\x00\x00\x00V400\x04\x00\x00\x00\x04\x00\x00\x00J\x00\x00\x00\x05\x00\x00\x00z9\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\x0c\x00\x00\x00\x05\x00\x00\x00V400\x04\x00\x00\x00\x04\x00\x00\x00W\x00\x00\x00\x11\x00\x00\x00iBulletHeight:\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\r\x00\x00\x00\x05\x00\x00\x00V1200\x04\x00\x00\x00\x04\x00\x00\x00t\x00\x00\x00\x12\x00\x00\x00BtResourcePathV\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.String(\x00\x00\x00\x05\x00\x00\x00VWrapperAI/Hero/HeroCommonAutoAI\x04\x00\x00\x00\x04\x00\x00\x00\x85\x00\x00\x00\x0f\x00\x00\x00deadAgePathj\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.String<\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Hero/542_Tachi/skill/Death\x04\x00\x00\x00\x04\x00\x00\x00PK\x01\x02\x1e\x03\n\x00\x00\x00\x00\x00\x00\x00!\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0c\x00\x00\x00\x00\x00\x00\x00\x00\x00\x10\x00\xedA\x00\x00\x00\x00Prefab_Hero/PK\x01\x02\x1e\x03\n\x00\x00\x00\x00\x00\x00\x00!\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x16\x00\x00\x00\x00\x00\x00\x00\x00\x00\x10\x00\xedA*\x00\x00\x00Prefab_Hero/542_Tachi/PK\x01\x02\x1e\x03\n\x00\x00\x00\x00\x00\x00\x00!\x00\xab%\xb5\xdc\x86\x1c\x00\x00\x86\x1c\x00\x00/\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xa4\x81^\x00\x00\x00Prefab_Hero/542_Tachi/542_Tachi_actorinfo.bytesPK\x05\x06\x00\x00\x00\x00\x03\x00\x03\x00\xdb\x00\x00\x001\x1d\x00\x00\x00\x00PK\x03\x04\n\x00\x00\x00\x00\x00\x00\x00!\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\n\x00\x00\x00121_MiYue/PK\x03\x04\n\x00\x00\x00\x00\x00\x00\x00!\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x10\x00\x00\x00121_MiYue/skill/PK\x03\x04\n\x00\x00\x00\x00\x00\x00\x00!\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x1a\x00\x00\x00121_MiYue/skill/AutoChess/PK\x03\x04RefParam="false"/>\n\t\t\t\t<bool name="bBulletPos" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<TemplateObject name="lookTargetId" objectName="None" id="-1" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bAlwaysLookTarget" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bLookTarget" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bBulletDir" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="applyActionSpeedToAnimation" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bBullerPosDir" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="b1stTickParentRot" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bHideWhenDead" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bRotateFollowCamera" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bIgnoreWhenHideModel" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bUse3DUICamerang name="tag" value="" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="applyActionSpeedToAnimation" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="applyActionSpeedToParticle" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="sightRadius" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bSameVisibleAsAttacker" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bVisibleByFow" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bUseSkinAdvance" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<TemplateObject name="visionActorId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bRefreshVision" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bInvisibleBullet" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bForbidBulletInObstacle" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bForbidTargetOutOfNavmeshConvexHull" va\x00\x19\x00\x00\x00particlesInFirstLayerw\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCusb\x00\x00\x00\x08\x00\x00\x00TypeSystem.Collections.Generic.List`1[AssetRefAnalyser.Pair`2[System.String,System.Int32]]\x04\x00\x00\x00\x06\x05\x00\x00\x04\x00\x00\x00\x1e\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xb7\x00\x00\x00\x02\x00\x00\x00f\x00\x00\x00\x06\x00\x00\x00v1T\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.String&\x00\x00\x00\x05\x00\x00\x00Vprefab_characters/commonempty\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V2\x04\x00\x00\x00\x04\x00\x00\x00F\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xdf\x00\x00\x00\x02\x00\x00\x00\x8e\x00\x00\x00\x06\x00\x00\x00v1|\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringN\x00\x00\x00\x05\x00\x00\x00Vprefab_skill_effects/hero_skill_effects/129_dianwei/dianwei_attack_01\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00M\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xe6\x00\x00\x00\x02\x00\x00\x00\x95\x00\x00\x00\x06\x00\x00\x00v1\x83\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringU\x00\x00\x00\x05\x00\x00\x00Vprefab_skill_effects/hero_skill_effects/129_dianwei/dianwei_attack02_spell01\x04\x00\x00P\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x14\x00\x00\x004EEC4F2E66D84324_##\x00\x14\x00\x00\x0022CA5E1185A20996_##\x00\n\x00\x00\x0011084.png\x00\x01\x00\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x01\xa2\x00\x00\x00\\R\x00\x00\x02\x00\x01\x01=\x00\x00\x00Prefab_Skill_Effects/Inner_Game_Effect/kill/Kill_78_bleachVP\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x14\x00\x00\x009C5DF28AAE7D3EE2_##\x00\x14\x00\x00\x00D24D8A620C89E63A_##\x00\n\x00\x00\x0021084.png\x00\x01\x00\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x01\xa6\x00\x00\x00ly\x00\x00\x03\x00\x01\x01A\x00\x00\x00Prefab_Skill_Effects/Inner_Game_Effect/sprint/sprint_78_bleachVP\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x14\x00\x00\x00849FC2788990326B_##\x00\x14\x00\x00\x00E94BDB26D3AF7FEB_##\x00\n\x00\x00\x0031084.png\x00\x01\x00\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x01\xa5\x00\x00\x00M+\x00\x00\x01\x00\x01\x01@\x00\x00\x00Prefab_Skill_Effects/Inner_Game_Effect/returncity/return_5V5_01\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x14\x00\x00\x00ACA13FE146E55BC7_##\x00\x14\x00\x00\x00F3CFA939C7E48289_##\x00\n\x00\x00\x0011085.png\x00\x01\x00\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x01\xc9\x00\x00\x00*\xa0\x00\x00\x04\x00\x01\x011\x00\x00\x00Prefab_Skill_Effects/Emoji_Effect/Emoji_houyi_01\x00\x00\x00\x00\x00\x18\x00\x00\x00Play_Emoji_GeneralPopup\x00\x1d\x00\x00\x00Play_Emoji_GeneralPopup_Down\x00\x14\x00\x00\x009DF7DA730FC32408_##\x00\x14\x00\x00\x00559A118E1D79C256_##\x00\n\x00\x00\x0041002.png\x00\x01\x00\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x01\xc7\x00\x00\x00+\xa0\x00\x00\x04\x00\x01\x01/\x00\x00\x00Prefab_Skill_Effects/Emoji_Effect/Emoji_jin_01\x00\x00\x00\x00\x00\x18\x00\x00\x00Play_Emoji_GeneralPopup\x00\x1d\x00\x00\x00Play_Emoji_GeneralPopup_Down\x00\x14\x00\x00\x0084D3846A3B38B40D_##\x00\x14\x00\x00\x00D3B4AFBD692854AB_##\x00\n\x00\x00\x0041003.png\x00\x01\x00\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x01\xc8\x00\x00\x00,\xa0\x00\x00\x04\x00\x01\x010\x00\x00\x00Prefngle name="randRotEnd" x="0.000" y="0.000" z="0.000" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bUseTargetSkinEffect" value="false" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="SpawnBulletTick0" eventType="SpawnBulletTick" guid="7d755f67-9943-4d08-b439-ce9215f3a028" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.417" b="1.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Event eventName="SpawnBulletTick" time="0.200" isDuration="false">\n\t\t\t\t<TemplateObject name="targetId" objectName="\xe6\x94\xbb\xe5\x87\xbb\xe8\x80\x85" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<TemplateObject name="targetPosActorId" objectName="None" id="-1" isTemp="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<TemplateObject name="referenceObjectId" objectName="None" id="-1" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<String name="ActionName" value="prefab_characters/prefab_hero/190_zhugeliang/skill/AutoChess/aca1b1" refvalue="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bSpecialBuffEffect" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bActionCtrlObjs" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bLayOnNavMesh" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bInvisibleSelf" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bInvisibleEnemy" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bInvisibleTeamNotSelf" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<String name="syncAnimationName" value="" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="MoveBulletDuration0" eventType="MoveBulletDuration" guid="a4b4420f-87ae-4a8f-8c74-f5b800394aec" enabled="true" refParamName="" useRefParam="false" r="1.000" g="0.000" b="0.367" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Event eventName="MoveBulletDuration" time="0.000" length="0.533" isDpeSystem.UInt32\x0e\x00\x00\x00\x05\x00\x00\x00V50002\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00\x06\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.UInt32,System.Int32]\x04\x00\x00\x00\x9f\x00\x00\x00\x02\x00\x00\x00N\x00\x00\x00\x06\x00\x00\x00v1<\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.UInt32\x0e\x00\x00\x00\x05\x00\x00\x00V50000\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00\xe4\x01\x00\x00\x19\x00\x00\x00particlesInFirstLayerw\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCusb\x00\x00\x00\x08\x00\x00\x00TypeSystem.Collections.Generic.List`1[AssetRefAnalyser.Pair`2[System.String,System.Int32]]\x04\x00\x00\x00L\x01\x00\x00\x01\x00\x00\x00D\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xdd\x00\x00\x00\x02\x00\x00\x00\x8c\x00\x00\x00\x06\x00\x00\x00v1z\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringL\x00\x00\x00\x05\x00\x00\x00VPrefab_Skill_Effects/Common_Effects/EF_PVP_M_11DefenseTower_Blue_01\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00)\x03\x00\x00\x1d\x00\x00\x00hurtParticlesInOtherLayerw\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCusb\x00\x00\x00\x08\x00\x00\x00TypeSystem.Collections.Generic.List`1[AssetRefAnalyser.Pair`2[System.String,System.Int32]]\x04\x00\x00\x00\x8d\x02\x00\x00\x02\x00\x00\x00B\x01\x00\x00t name="\xe5\xa2\x9e\xe5\x8a\xa0\xe9\x87\x91\xe9\x92\xb1\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe6\x94\xb9\xe5\x8f\x98\xe8\x8b\xb1\xe9\x9b\x84\xe7\x94\x9f\xe5\x91\xbd\xe6\x97\xb6\xe9\x95\xbf"/>\n\t\t\t\t\t<uint name="\xe7\xa6\xbb\xe5\xbc\x80\xe6\x94\xbb\xe5\x87\xbb\xe8\x80\x85\xe4\xb8\x80\xe5\xae\x9a\xe8\x8c\x83\xe5\x9b\xb4\xe5\x90\x8e\xe6\xb8\x85\xe9\x99\xa4BUFF"/>\n\t\t\t\t\t<uint name="\xe6\x8c\x87\xe5\xae\x9a\xe7\x9b\xae\xe6\xa0\x87\xe4\xbc\xa4\xe5\xae\xb3\xe5\x8a\xa0\xe6\x88\x90"/>\n\t\t\t\t\t<uint name="\xe9\x99\xa4\xe7\x9b\xae\xe6\xa0\x87\xe5\xa4\x96\xe5\x85\x8d\xe7\x96\xab\xe6\x8e\xa7\xe5\x88\xb6"/>\n\t\t\t\t\t<uint name="\xe5\x87\x8f\xe9\x80\x9f\xe6\x8a\xb5\xe6\x8a\x97"/>\n\t\t\t\t\t<uint name="\xe8\xa7\xa3\xe9\x99\xa4\xe5\x87\x8f\xe9\x80\x9f\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe5\x85\x8d\xe7\x96\xab\xe6\xad\xbb\xe4\xba\xa1"/>\n\t\t\t\t\t<uint name="\xe8\x83\xbd\xe9\x87\x8f\xe6\xb6\x88\xe8\x80\x97\xe5\x89\x8a\xe5\x87\x8f"/>\n\t\t\t\t\t<uint name="\xe5\xa2\x9e\xe5\x8a\xa0\xe8\xb6\xb3\xe7\x90\x83\xe8\x83\xbd\xe9\x87\x8f"/>\n\t\t\t\t\t<uint name="\xe7\x89\xb9\xe6\xae\x8a\xe6\x95\x88\xe6\x9e\x9c\xe5\xa5\x89\xe7\x8c\xae"/>\n\t\t\t\t\t<uint name="\xe5\xa2\x9e\xe5\x8a\xa0\xe8\x87\xaa\xe5\xae\x9a\xe4\xb9\x89\xe8\x83\xbd\xe9\x87\x8f"/>\n\t\t\t\t\t<uint name="\xe8\xa7\x92\xe8\x89\xb2\xe9\x87\x8d\xe7\x94\x9f"/>\n\t\t\t\t\t<uint name="\xe8\x83\xbd\xe9\x87\x8f\xe8\x8e\xb7\xe5\x8f\x96\xe5\x89\x8a\xe5\x87\x8f\xe6\xaf\x94\xe4\xbe\x8b"/>\n\t\t\t\t\t<uint name="\xe6\x8f\x90\xe9\xab\x98\xe7\x94\x9f\xe5\x91\xbd\xe4\xba\x94\xe5\x9b\x9e"/>\n\t\t\t\t\t<uint name="\xe9\x99\x8d\xe4\xbd\x8e\xe7\x94\x9f\xe5\x91\xbd\xe4\xba\x94\xe5\x9b\x9e"/>\n\t\t\t\t\t<uint name="\xe6\x8f\x90\xe9\xab\x98\xe9\xad\x94\xe6\xb3\x95\xe4\xba\x94\xe5\x9b\x9e"/>\n\t\t\t\t\t<uint name="\xe9\x99\x8d\xe4\xbd\x8e\xe9\xad\x94\xe6\xb3\x95\xe4\xba\x94\xe5\x9b\x9e"/>\n\t\t\t\t\t<uint name="\xe5\xbf\xbd\xe7\x95\xa5\xe9\x98\xb2\xe5\xbe\xa1\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe5\xb1\x9e\xe6\x80\xa7\xe4\xba\x92\xe7\x9b\xb8\xe5\xa2\x9e\xe7\x9b\x8a\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe4\xb8\xbb\xe4\xba\xba\xe5\xb1\x9e\xe6\x80\xa7\xe8\xbd\xac\xe5\x8c\x96\xe7\xbb\x99\xe5\xae\xa0\xe7\x89\xa9"/>\n\t\t\t\t\t<uint name="\xe6\x81\x90\xe6\x83\xa7\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe9\x99\x90\xe5\x88\xb6\xe5\x8d\x95\xe6\xac\xa1\xe4\xbc\xa4\xe5\xae\xb3\xe4\xb8\x8a\xe4\xb8\x8b\xe9\x99\x90\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe5\x85\x8d\xe7\x96\xab\xe6\x8a\x80\xe8\x83\xbd\xe9\x80\x89\xe4\xb8\xad"/>\n\t\t\t\t\t<uint name="\xe6\xb6\x88\xe8\x80\x97\xe6\xb3\x95\xe5\x8a\x9b\xe5\x80\xbc\xe6\x8a\xb5\xe6\x8c\xa1\xe4\xbc\xa4\xe5refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="MaxTriggerCount" value="-1" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="MaxSelfBuffCount" value="-1" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="MaxTargetBuffCount" value="-1" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bTotalHitCount" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bEdgeCheck" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bExtraBuff" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="SelfSkillCombineID_1" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="SelfSkillCombineID_2" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="SelfSkillCombineID_3" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="TargetSkillCombine_1" value="505100" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="TargetSkillLeaveRemove_1" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="TargetSkillCombine_2" value="505120" refPSetAttackDirDuration0" eventType="SetAttackDirDuration" guid="13f98c0c-0c95-4e18-aeb2-1fef43e76e8b" enabled="true" useRefParam="false" refParamName="" r="1.000" g="0.333" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Event eventName="SetAttackDirDuration" time="0.000" length="0.050" isDuration="true">\n\t\t\t\t<TemplateObject name="attackerId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bForceRotate" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bImmediateRotate" value="false" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="ForbidAbilityDuration0" eventType="ForbidAbilityDuration" guid="70d891be-ca4c-4c49-af6f-53ed54d35f4b" enabled="true" useRefParam="false" refParamName="" r="1.000" g="0.283" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Event eventName="ForbidAbilityDuration" time="0.000" length="0.200" isD name="\xe5\xa2\x9e\xe5\x8a\xa0\xe6\x80\x92\xe6\xb0\x94\xe5\x80\xbc"/>\n\t\t\t\t\t<uint name="\xe6\x94\xb9\xe5\x8f\x98\xe6\xb3\x95\xe7\x90\x83\xe6\xa7\xbd\xe4\xbd\x8d"/>\n\t\t\t\t\t<uint name="\xe6\xa0\xb9\xe6\x8d\xae\xe6\x8a\xa4\xe7\x94\xb2\xe5\x80\xbc\xe5\xa2\x9e\xe5\x8a\xa0\xe6\x94\xbb\xe5\x87\xbb\xe5\x8a\x9b"/>\n\t\t\t\t\t<uint name="\xe6\xa0\xbc\xe6\x8c\xa1\xe4\xbc\xa4\xe5\xae\xb3"/>\n\t\t\t\t\t<uint name="\xe5\xa2\x9e\xe5\xa4\xa7\xe8\xa7\x86\xe9\x87\x8e\xe5\x8d\x8a\xe5\xbe\x84"/>\n\t\t\t\t\t<uint name="\xe5\x8d\x95\xe4\xb8\xaa\xe6\x8a\x80\xe8\x83\xbd\xe5\x90\xb8\xe8\xa1\x80"/>\n\t\t\t\t\t<uint name="\xe5\x8f\x8d\xe5\xbc\xb9"/>\n\t\t\t\t\t<uint name="\xe4\xbc\xa4\xe5\xae\xb3\xe8\xa7\xa6\xe5\x8f\x91\xe6\x8a\x80\xe8\x83\xbd\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe5\x87\x8f\xe5\xb0\x91\xe5\xa4\x8d\xe6\xb4\xbb\xe6\x97\xb6\xe9\x97\xb4"/>\n\t\t\t\t\t<uint name="\xe5\x87\x8f\xe5\xb0\x91\xe6\xb3\x95\xe6\x9c\xaf\xe4\xbc\xa4\xe5\xae\xb3"/>\n\t\t\t\t\t<uint name="\xe5\x85\x8d\xe7\x96\xab\xe8\xa7\x92\xe8\x89\xb2\xe6\x8a\x80\xe8\x83\xbd"/>\n\t\t\t\t\t<uint name="\xe6\xa7\xbd\xe4\xbd\x8d\xe4\xbc\xa4\xe5\xae\xb3\xe5\x8a\xa0\xe6\x88\x90\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe5\xbb\xb6\xe9\x95\xbf\xe6\x8a\x80\xe8\x83\xbd\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe5\xb1\x9e\xe6\x80\xa7\xe8\xbd\xac\xe6\x8d\xa2"/>\n\t\t\t\t\t<uint name="\xe7\xb1\xbb\xe5\x9e\x8b\xe4\xbc\xa4\xe5\xae\xb3\xe5\x8a\xa0\xe6\x88\x90\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe5\xa2\x9e\xe5\x8a\xa0\xe6\x9c\x80\xe5\xa4\xa7\xe6\xb3\x95\xe5\x8a\x9b\xe5\x80\xbc"/>\n\t\t\t\t\t<uint name="\xe5\x87\x8f\xe5\xb0\x91\xe6\x9c\x80\xe5\xa4\xa7\xe6\xb3\x95\xe5\x8a\x9b\xe5\x80\xbc"/>\n\t\t\t\t\t<uint name="\xe6\x94\xb9\xe5\x8f\x98\xe8\xae\xad\xe8\xaf\xab\xe5\x80\xbc"/>\n\t\t\t\t\t<uint name="\xe6\x94\xb9\xe5\x8f\x98\xe9\x94\x90\xe6\xb0\x94\xe5\x80\xbc"/>\n\t\t\t\t\t<uint name="\xe5\x85\xb1\xe4\xba\xab\xe5\x85\x8d\xe7\x96\xab\xe6\x8e\xa7\xe5\x88\xb6"/>\n\t\t\t\t\t<uint name="\xe5\x85\xb1\xe4\xba\xab\xe4\xbc\xa4\xe5\xae\xb3"/>\n\t\t\t\t\t<uint name="\xe5\x8f\x8d\xe5\x87\xbb\xe6\x99\xae\xe6\x94\xbb\xe4\xbc\xa4\xe5\xae\xb3"/>\n\t\t\t\t\t<uint name="\xe4\xbc\xa4\xe5\xae\xb3\xe5\x89\x8d\xe8\xb0\x83\xe6\x95\xb4\xe5\x8f\x97\xe5\x88\xb0\xe4\xbc\xa4\xe5\xae\xb3"/>\n\t\t\t\t\t<uint name="\xe4\xbc\xa4\xe5\xae\xb3\xe5\x89\x8d\xe8\xb0\x83\xe6\x95\xb4\xe9\x80\xa0\xe6\x88\x90\xe4\xbc\xa4\xe5\xae\xb3"/>\n\t\t\t\t\t<uint name="\xe8\x83\x8c\xe5\x90\x8e\xe6\x94\xbb\xe5\x87\xbb\xe6\x9a\xb4\xe5\x87\xbb"/>\n\t\t\t\t\t<uint name="\xe6\x9a\xb4\xe5\x87\xbb\xe7\x8e\x87\xe8\xbd\xac\xe5\x8c\x96\xe6\x9a\xb4\xe5\x87\xbb\xe4\xbc\xa4\xe5\xae\xb3 name="excuteMoveCmd" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="immediaRotate" value="false" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="PlayMSES\x07\x00\x00\x00\x08\x00\x00\x00\x10\x00\x00\x00aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00UTF-8\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x000ed9c5e8c7fd9b42e102b09260202589\x00\x00\x00\x00\x8c\x00\x00\x00\x00\x00\x00\x00\x04\x00\x00\x00`\xea\x00\x00\x04\x00\x00\x00a\xea\x00\x00\x04\x00\x00\x00b\xea\x00\x00\x04\x00\x00\x00c\xea\x00\x00\x04\x00\x00\x00d\xea\x00\x00\x04\x00\x00\x00e\xea\x00\x00\x04\x00\x00\x00f\xea\x00\x00\x04\x00\x00\x00g\xea\x00\x00\x04\x00\x00\x00h\xea\x00\x00\x04\x00\x00\x00i\xea\x00\x00\x04\x00\x00\x00j\xea\x00\x00\x04\x00\x00\x00k\xea\x00\x00\x04\x00\x00\x00l\xea\x00\x00\x04\x00\x00\x00m\xea\x00\x00\x04\x00\x00\x00n\xea\x00\x00\x04\x00\x00\x00o\xea\x00\x00MSES\x07\x00\x00\x00\xb6\x00\x00\x00\x00\x01\x00\x00aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00UTF-8\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0024e234988d548d1822de209cfbd17add\x00\x00\x00\x00\x8c\x00\x00\x00\x00\x00\x00\x00|\x01\x00\x00\xe9\x03\x00\x00\x05\x00\x00\x00Body\x00\x05\x00\x00\x00Hair\x00O\x00\x00\x00Characters/Hero/116_JingKe/Component/Textures/1161_JingKe_Hair_RT_00_D_512.tga\x00W\x00\x00\x00Characters/Hero/116_JingKe/Component/Textures/1161_JingKe_Hair_RT_Alpha_512_Mask.bytes\x00O\x00\x00\x00Characters/Hero/116_JingKe/Component/Textures/1161_JingKe_Hair_RT_00_D_256.tga\x00W\x00\x00\x00Characters/Hero/116_JingKe/Component/Textures/1161_JingKe_Hair_RT_Alpha_256_Mask.bytes\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00x\x01\x00\x00\xea\x03\x00\x00\x05\x00\x00\x00Body\x00\x01\x00\x00\x00\x00O\x00\x00\x00ChParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bUseSpecifiedDir" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<Vector3i name="specifiedDir" x="0" y="0" z="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bReachDestStop" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bStopOnNavEdge" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bDelayLeave" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="randomRotateRange" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bKeepRelateDistance" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bOptimizeLanding" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bDontFallInWall" value="false" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="HitTriggerDuration1" eventType="HitTriggerDuration" guid="ed80eb7a-cbd8-4b36-a5da-860e3ab6f453" enabled="true" refParamName="" useRefParam="false" r="1.000" g="0.000" b="0.383" exeProSmall" type="int" value="5000" />\r\n    <par name="c_HideContinueSelfHP_ConSmall" type="int" value="7000" />\r\n  </pars>\r\n  <node class="SelectorLoop" version="1" id="0">\r\n    <node class="WithPrecondition" version="1" id="40">\r\n      <node class="Action" version="1" id="42">\r\n        <property Method="Self.NucleusDrive::Logic::ActorBaseAgent::IsDeadState()" />\r\n        <property PreconditionFailResult="BT_FAILURE" />\r\n        <property ResultOption="BT_INVALID" />\r\n      </node>\r\n      <node class="Sequence" version="1" id="51">\r\n        <node class="Action" version="1" id="25">\r\n          <property Method="Self.NucleusDrive::Logic::CombatAgent::SetCurrCombatDecision(Idle,32)" />\r\n          <property PreconditionFailResult="BT_FAILURE" />\r\n          <property ResultOption="BT_INVALID" />\r\n        </node>\r\n        <node class="Action" version="1" id="41">\r\n          <property Method="Self.NucleusDrive::Logic::CombatAgent::SwitchMicroTree(&quot;WrapperAI/Hierarchical/MicroAIs/HeroMicroIdelAI&quot;,true)" />\r\n="" useRefParam="false"/>\n\t\t\t\t<bool name="bForceClearSkillIndicator" value="false" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="SkillInputCacheDuration0" eventType="SkillInputCacheDuration" guid="a74d46ba-4213-46ba-a7ec-e1f30bd87c8a" enabled="true" refParamName="" useRefParam="false" r="0.000" g="0.917" b="1.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Event eventName="SkillInputCacheDuration" time="0.000" length="0.400" isDuration="true">\n\t\t\t\t<TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="cacheSkill" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bReturnCacheWhenLeaving" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forceCacheSkill" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="notForceCacheSkill0" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="notForceCacheSkill1"!\x00E/\x07\xb9T\x0e\x00\x00T\x0e\x00\x00\x1d\x00\x00\x00156_ZhangLiang/skill/A4B1.xml\xef\xbb\xbf<?xml version="1.0" encoding="utf-8"?>\r\n<Project>\r\n  <TemplateObjectList>\r\n    <TemplateObject objectName="\xe6\x94\xbb\xe5\x87\xbb\xe8\x80\x85" id="0" isTemp="false" />\r\n    <TemplateObject objectName="target" id="1" isTemp="false" />\r\n    <TemplateObject objectName="bullet" id="2" isTemp="true" />\r\n  </TemplateObjectList>\r\n  <RefParamList>\r\n    <uint name="156a4b1" value="0" refParamName="" useRefParam="false" />\r\n  </RefParamList>\r\n  <Action tag="" length="5.000" loop="false">\r\n    <Track trackName="SpawnLiteObjDuration0" eventType="SpawnLiteObjDuration" guid="a108b9de-b380-464d-ad3f-97838128e929" enabled="true" refParamName="" useRefParam="false" r="0.417" g="0.000" b="1.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\r\n      <Event eventName="SpawnLiteObjDuration" time="0.000" length="3.000" isDuration="true">\r\n        <String name="OutputLiteBulletName" value="156a4b1" refParamName="" useRefParam="false" />\r\n        <uint name="ConfigID" valisDuration="false">\n\t\t\t\t<Enum name="SkillFuncType" value="0" refParamName="" useRefParam="false">\n\t\t\t\t\t<uint name="\xe7\x89\xa9\xe7\x90\x86\xe4\xbc\xa4\xe5\xae\xb3"/>\n\t\t\t\t\t<uint name="\xe6\xb3\x95\xe6\x9c\xaf\xe4\xbc\xa4\xe5\xae\xb3"/>\n\t\t\t\t\t<uint name="\xe7\x9c\x9f\xe5\xae\x9e\xe4\xbc\xa4\xe5\xae\xb3"/>\n\t\t\t\t\t<uint name="\xe5\x9b\x9e\xe5\xa4\x8d\xe7\x94\x9f\xe5\x91\xbd\xe5\x80\xbc"/>\n\t\t\t\t\t<uint name="\xe5\xa2\x9e\xe5\x8a\xa0\xe6\x94\xbb\xe5\x87\xbb\xe9\x80\x9f\xe5\xba\xa6"/>\n\t\t\t\t\t<uint name="\xe5\x87\x8f\xe5\xb0\x91\xe6\x94\xbb\xe5\x87\xbb\xe9\x80\x9f\xe5\xba\xa6"/>\n\t\t\t\t\t<uint name="\xe5\xa2\x9e\xe5\x8a\xa0\xe7\xa7\xbb\xe5\x8a\xa8\xe9\x80\x9f\xe5\xba\xa6"/>\n\t\t\t\t\t<uint name="\xe5\x87\x8f\xe5\xb0\x91\xe7\xa7\xbb\xe5\x8a\xa8\xe9\x80\x9f\xe5\xba\xa6"/>\n\t\t\t\t\t<uint name="\xe6\x8f\x90\xe9\xab\x98\xe6\x94\xbb\xe5\x87\xbb\xe5\x8a\x9b"/>\n\t\t\t\t\t<uint name="\xe9\x99\x8d\xe4\xbd\x8e\xe6\x94\xbb\xe5\x87\xbb\xe5\x8a\x9b"/>\n\t\t\t\t\t<uint name="\xe5\x90\xb8\xe8\xa1\x80"/>\n\t\t\t\t\t<uint name="\xe5\xa2\x9e\xe5\x8a\xa0\xe6\x8a\xa4\xe7\x94\xb2"/>\n\t\t\t\t\t<uint name="\xe5\x87\x8f\xe5\xb0\x91\xe6\x8a\xa4\xe7\x94\xb2"/>\n\t\t\t\t\t<uint name="\xe5\xa2\x9e\xe5\x8a\xa0\xe6\x8a\x97\xe6\x80\xa7"/>\n\t\t\t\t\t<uint name="\xe5\x87\x8f\xe5\xb0\x91\xe6\x8a\x97\xe6\x80\xa7"/>\n\t\t\t\t\t<uint name="\xe5\x85\x8d\xe7\x96\xab\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe5\x87\x8f\xe5\xb0\x91\xe6\x8a\x80\xe8\x83\xbdCD"/>\n\t\t\t\t\t<uint name="\xe5\xa2\x9e\xe5\x8a\xa0\xe6\xb3\x95\xe6\x9c\xaf\xe5\xbc\xba\xe5\xba\xa6"/>\n\t\t\t\t\t<uint name="\xe5\x87\x8f\xe5\xb0\x91\xe6\xb3\x95\xe6\x9c\xaf\xe5\xbc\xba\xe5\xba\xa6"/>\n\t\t\t\t\t<uint name="\xe5\xa2\x9e\xe5\x8a\xa0\xe6\x9a\xb4\xe5\x87\xbb\xe7\x8e\x87"/>\n\t\t\t\t\t<uint name="\xe5\x87\x8f\xe5\xb0\x91\xe6\x9a\xb4\xe5\x87\xbb\xe7\x8e\x87"/>\n\t\t\t\t\t<uint name="\xe5\xa2\x9e\xe5\x8a\xa0\xe6\x9c\x80\xe5\xa4\xa7\xe7\x94\x9f\xe5\x91\xbd"/>\n\t\t\t\t\t<uint name="\xe5\x87\x8f\xe5\xb0\x91\xe6\x9c\x80\xe5\xa4\xa7\xe7\x94\x9f\xe5\x91\xbd"/>\n\t\t\t\t\t<uint name="\xe5\xa2\x9e\xe5\x8a\xa0\xe7\x89\xa9\xe7\x90\x86\xe7\xa9\xbf\xe9\x80\x8f"/>\n\t\t\t\t\t<uint name="\xe5\x87\x8f\xe5\xb0\x91\xe7\x89\xa9\xe7\x90\x86\xe7\xa9\xbf\xe9\x80\x8f"/>\n\t\t\t\t\t<uint name="\xe5\xa2\x9e\xe5\x8a\xa0\xe6\xb3\x95\xe6\x9c\xaf\xe7.String\x0f\x00\x00\x00\x05\x00\x00\x00VSpell3\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00\t\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xa2\x00\x00\x00\x02\x00\x00\x00Q\x00\x00\x00\x06\x00\x00\x00v1?\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.String\x11\x00\x00\x00\x05\x00\x00\x00VSpell3_1\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00MSES\x07\x00\x00\x00\x1c\x00\x00\x00\xe0\x01\x00\x00aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00UTF-8\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0055da304ff85c361e25965639354f5378\x00\x00\x00\x00\x8c\x00\x00\x00\x00\x00\x00\x00\x18\x00\x00\x00\x01\x00\x00\x00%w\x00\x00\x10\'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x1e\x00\x00\x00\x18\x00\x00\x00\x01\x00\x00\x00&w\x00\x00\x04)\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00(\x00\x00\x00\x18\x00\x00\x00\x01\x00\x00\x00\'w\x00\x00\xf8*\x00\x00\x00\x00\x00\x00\x00\x00\x00\x002\x00\x00\x00\x18\x00\x00\x00\x01\x00\x00\x00(w\x00\x00\xec,\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00<\x00\x00\x00\x18\x00\x00\x00\x01\x00\x00\x00)w\x00\x00\xe0.\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00P\x00\x00\x00\x18\x00\x00\x00\x01\x00\x00\x00*w\x00\x00\xc82\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00d\x00\x00\x00\x18\x00\x00\x00\x02\x00\x00\x00%w\x00\x00\x10\'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x1e\x00\x00\x00\x18\x00\x00\x00\x02\x00\x00\x00&w\x00\x00\x04)\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00(\x00\x00\x00\x18\x00\x00\x00\x02\x00\x00\x00\'w\x00\x00\xf8*\x00\x00\x00\x00\x00\x00\x00\x00\x00\x002\x00\x00\x00\x18\x00\x00\x00\x02\x00\x00\x00(w\x00\x00\xec,\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00<\x00\x00\x00\x18\x00\x00\x00\x02\x00\x00\x00)w\x00\x00\xe0.\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00P\x00\x00\x00\x18\x00\x00\x00\x02\x00\x00\x00*w\x00\x00\xc82\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00d\x00\x00\x00\x18\x00\x00\x00\x03\x00\x00\x00%w\x00\x00\x10\'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x1e\x00\x00\x00\x18\x00\x00\x00\x03\x00\x00\x00&w\x00\x00\x04)\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00(\x00\x00\x00\x18\x00\x00\x00\x03\x00\x00\x00\'w\x00\x00\xf8*\x00\x00\x00\x00\x00\x00\x00\x00\x00\x002\x00\x00\x00\x18\x00\x00\x00\x03\x00\x00\x00(w\x00\x00\xec,\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00<\x00\x00\x00\x18\x00\x00\x00\x03\x00\x00\x00)w\x00\x00\xe0.\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00P\x00\x00\x00\x18\x00\x00\x00\x03\x00\x00\x00*w\x00\x00\xc82\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00d\x00\x00\x00\x18\x00\x00\x00\x04\x00\x00\x00%w\x00\x00rRepeatedly" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="overrideCDValue" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="triggerRatio" value="0" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t</Action>\n</Project>\n\nPK\x03\x04\n\x00\x00\x00\x00\x00\x00\x00!\x00\xa0\x04\xec\x038=\x00\x008=\x00\x00\x1a\x00\x00\x00107_Zhaoyun/skill/A1E1.xml<?xml version="1.0" encoding="utf-8"?>\n<Project>\n\t<TemplateObjectList>\n\t\t<TemplateObject objectName="self" id="0" isTemp="false"/>\n\t\t<TemplateObject objectName="target" id="1" isTemp="false"/>\n\t</TemplateObjectList>\n\t<RefParamList>\n\t\t<Vector3i name="_BulletDir" x="0" y="0" z="0" refParamName="" useRefParam="false"/>\n\t</RefParamList>\n\t<Action tag="" length="0.500" loop="false">\n\t\t<Track trackName="FilterTargetType6" eventType="FilterTargetType" guid="20f64bb4-0d0e-40ed-91b4-7ee34475407e" enabled="true" useRefParam="false" refParamName="" r="0.000" g="1.000" b="0.083" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Event eventName="FilterTargetType" timetem.StringB\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Monster/Mst_87_Monkey/skill/M1A2\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00:\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xd3\x00\x00\x00\x02\x00\x00\x00\x82\x00\x00\x00\x06\x00\x00\x00v1p\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringB\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Monster/Mst_87_Monkey/skill/A1E1\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x009\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xd2\x00\x00\x00\x02\x00\x00\x00\x81\x00\x00\x00\x06\x00\x00\x00v1o\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringA\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Hero/PassiveResource/JungleHeal\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00;\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xd4\x00\x00\x00\x02\x00\x00\x00\x83\x00\x00\x00\x06\x00\x00\x00v1q\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringC\x00\x00\x00\x05\x00\x00\x00Vprefab_characters/prefab_hero/PassiveResource/JungleHealB1\x04\x00\x00\x00\x04\x00cts/hero_skill_effects/199_li/li_attack01_spll01\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00G\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xe0\x00\x00\x00\x02\x00\x00\x00\x8f\x00\x00\x00\x06\x00\x00\x00v1}\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringO\x00\x00\x00\x05\x00\x00\x00Vprefab_skill_effects/hero_skill_effects/199_li/Li_attack_spell02_trail\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00B\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xdb\x00\x00\x00\x02\x00\x00\x00\x8a\x00\x00\x00\x06\x00\x00\x00v1x\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringJ\x00\x00\x00\x05\x00\x00\x00Vprefab_skill_effects/hero_skill_effects/199_li/li_attack_spell03b\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V2\x04\x00\x00\x00\x04\x00\x00\x00A\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xda\x00\x00\x00\x02\x00\x00\x00\x89\x00\x00\x00\x06\x00\x00\x00v1w\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringI\x00\x00\x00\x05\x00\x00\x00Vprefab_skill_effects/hero_skill_effects/199_li/li_attack_spell03\x04\x00\x00\x00\x04\x00em.StringN\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Hero/999_ChessPlayer/99940_ChessPlayer_Show2\x04\x00\x00\x00\x04\x00\x00\x00V\x00\x00\x00\x1a\x00\x00\x00PreloadAnimatorEffects0\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTArr\x1b\x00\x00\x00\x08\x00\x00\x00TypeSystem.String[]\x04\x00\x00\x00\x04\x00\x00\x00~\x01\x00\x00\x10\x00\x00\x00TransConfigsK\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTArr6\x00\x00\x00\x08\x00\x00\x00TypeAssets.Scripts.GameLogic.TransformConfig[]\x04\x00\x00\x00\x1b\x01\x00\x00\x02\x00\x00\x00`\x00\x00\x00\x0b\x00\x00\x00ElementI\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom4\x00\x00\x00\x08\x00\x00\x00TypeAssets.Scripts.GameLogic.TransformConfig\x04\x00\x00\x00\x04\x00\x00\x00\xb3\x00\x00\x00\x0b\x00\x00\x00ElementI\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom4\x00\x00\x00\x08\x00\x00\x00TypeAssets.Scripts.GameLogic.TransformConfig\x04\x00\x00\x00W\x00\x00\x00\x01\x00\x00\x00O\x00\x00\x00\t\x00\x00\x00Scale:\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.Single\x0c\x00\x00\x00\x05\x00\x00\x00V1.3\x04\x00\x00\x00\x04\x00\x00\x00i\x00\x00\x00!\x00\x00\x00bShadowCameraFollowLobbyActor<\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x1a\x00\x00\x00\x08\x00\x00\x00TypeSystem.Boolean\r\x00\x00\x00\x05\x00\x00\x00VTrue\x04\x00\x00\x00\x04\x00\x00\x00`\x00\x00\x00\x19\x00\x00\x00runAnimationBaseSpeed;\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.Single\r\x00\x00\x00\x05\x00\x00\x00V0.86\x04\x00\x00\x00\x04\x00\x00\x00k\x00\x00\x00\x14\x00\x00\x00SpecialFadeTimesK\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTArr6\x00\x00\x00\x08\x00\x00\x00TypeAssets.Scripts.GameLogic.SpeicalFadeTime[]\x04\x00\x00\x00\x04\x00\x00\x00S\x00\x00\x00\r\x00\x00\x00hudHeight:\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\r\x00\x00\x00\x05\x00\x00\x00V3000\x04\x00\x00\x00\x04\x00\x00\x00R\x00\x00\x00\x0e\x00\x00\x00LobbyScale8\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.Single\n\x00\x00\x00\x05\x00alue="5000" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="changeSkillID" value="11601" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="changeSkillID2" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="changeSkillID3" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="changeSkillID4" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bUseCombo" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="changeSkillID1Probability" value="100" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bUseStop" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="changeSkillID2Probability" value="100" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bUseSkillLevel" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="changeSkillID3Probability" value="100" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="changeSkillID4Probability" value="100" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="recoverSkillID" value="11600" ref\xe5\x87\xbb\xe6\x9d\x80\xe9\xa2\x9d\xe5\xa4\x96\xe7\xbb\x8f\xe9\xaa\x8c\x00\x02\x00\x10\'\x00\x00(#\x00\x00L\x1d\x00\x00p\x17\x00\x00\x94\x11\x00\x00\x94\x11\x00\x00\x94\x11\x00\x00\x94\x11\x00\x00\x94\x11\x00\x00\x94\x11\x00\x00\x02\x00\x02\x00\x10\'\x00\x00\x10\'\x00\x00\x00\x03\x00\x02\x00\x00\x00\x00\x00\xb8\x0b\x00\x00\x00\x10\'\x00\x00c\x00\x00\x00X\x00\x00\x00\x08\x00\x00\x00\x03\x00\r\x00\x00\x00\xe8\x8c\x83\xe5\x9b\xb4\xe5\xb9\xb3\xe5\x88\x86\x00\x02\x00\x10\'\x00\x00@\x1f\x00\x00d\x19\x00\x00\x88\x13\x00\x00\xa0\x0f\x00\x00\xa0\x0f\x00\x00\xa0\x0f\x00\x00\xa0\x0f\x00\x00\xa0\x0f\x00\x00\xa0\x0f\x00\x00\x04\x00\x01\x00\x00\x00\x00\x00\x88\x13\x00\x00\x01\x03\x00\x02\x00\x00\x00\x00\x00\x10\'\x00\x00\x01\x10\'\x00\x00{\x00\x00\x00Y\x00\x00\x00\x08\x00\x00\x00\x04\x00%\x00\x00\x00\xe8\x8c\x83\xe5\x9b\xb4\xe5\x86\x85\xe5\xb9\xb3\xe5\x88\x86\xef\xbc\x8c\xe5\x87\xbb\xe6\x9d\x80\xe9\xa2\x9d\xe5\xa4\x96\xe7\xbb\x8f\xe9\xaa\x8c\x00\x02\x00\x10\'\x00\x00@\x1f\x00\x00d\x19\x00\x00\x88\x13\x00\x00\xa0\x0f\x00\x00\xa0\x0f\x00\x00\xa0\x0f\x00\x00\xa0\x0f\x00\x00\xa0\x0f\x00\x00\xa0\x0f\x00\x00\x02\x00\x02\x00\x10\'\x00\x00p\x17\x00\x00\x00\x03\x00\x02\x00\x00\x00\x00\x00p\x17\x00\x00\x00\x10\'\x00\x00x\x00\x00\x00Z\x00\x00\x00\x08\x00\x00\x00\x05\x00"\x00\x00\x00\xe9\x98\xb5\xe8\x90\xa5\xe5\xb9\xb3\xe5\x88\x86\xef\xbc\x8c\xe5\x8a\xa9\xe6\x94\xbb\xe9\xa2\x9d\xe5\xa4\x96\xe7\xbb\x8f\xe9\xaa\x8c\x00\x02\x00\x10\'\x00\x00\x10\'\x00\x00\x10\'\x00\x00\x10\'\x00\x00\x10\'\x00\x00\x10\'\x00\x00\x10\'\x00\x00\x10\'\x00\x00\x10\'\x00\x00\x10\'\x00\x00\x01\x00\x02\x00\x00\x00\x00\x00\x10\'\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x10\'\x00\x00PK\x03\x04\n\x00\x00\x00\x00\x00\x00\x00!\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0c\x00\x00\x00Prefab_Hero/PK\x03\x04\n\x00\x00\x00\x00\x00\x00\x00!\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x18\x00\x00\x00Prefab_Hero/510_Liliana/PK\x03\x04\n\x00\x00\x00\x00\x00\x00\x00!\x00\xe9a\x8a\x18W5\x00\x00W5\x00\x003\x00\x00\x00Prefab_Hero/510_Liliana/510_Liliana_actorinfo.bytesW5\x00\x00\x08\x00\x00\x00ROOTD\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom/\x00\x00\x00\x08\x00\x00\x00TypeAssets.Scripts.GameLogic.CActorInfo\x04\x00\x00\x00\x035\x00\x00\x0e\x00\x00\x00Y\x00\x00\x00\r\x00\x00\x00ActorName@\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.String\x12\x00\x00\x00\x05\x00\x00\x00V\xe8\x8e\x89\xe8\x8e\x89\xe5\xae\x89\x04\x00\x00\x00\x04\x00\x00\x00\xeb\x01\x00\x00\x10\x00\x00\x00ArtPrefabLOD0\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTArr\x1b\x00\x00\x00\x08\x00\x00\x00TypeSystem.String[]\x04\x00\x00\x00\xa3\x01\x00\x00\x03\x00\x00\x00\x89\x00\x00\x00\x0b\x00\x00\x00Elementr\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringD\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Hero/510_Liliana/5101_Liliana_LOD1\x04\x00\x00\x00\x04\x00\x00\x00\x89\x00\x00\x00Param="false"/>\n\t\t\t\t<int name="iDelayDisappearTime" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bBulletPos" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bBulletDir" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="particleScaleGrow" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="enableMaxFollowTime" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<float name="maxFollowTime" value="0.000" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bindOnHUD" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<Enum name="showInStatus" value="0" refParamName="" useRefParam="false">\n\t\t\t\t\t<uint name="\xe4\xbb\xbb\xe6\x84\x8f\xe7\x8a\xb6\xe6\x80\x81"/>\n\t\t\t\t\t<uint name="Idle\xe7\x8a\xb6\xe6\x80\x81"/>\n\t\t\t\t\t<uint name="\xe7\xa7\xbb\xe5\x8a\xa8\xe7\x8a\xb6\xe6\x80\x81"/>\n\t\t\t\t\t<uint name="\xe6\xad\xbb\xe4\xba\xa1\xe7\x8a\xb6\xe6\x80\x81"/>\n\t\t\t\t\t<uint name="\xe5\x85\xb6\xe4\xbb\x96\xe7\x8a\xb6\xe6\x80\x81"/>\n\t\t\t\t\t<uint name="\xe8\x84\xb1\xe6\x88\x98\xe7\x8a\xb6\xe6\x80\x81"/>\n\t\t\t\t\t<uint name="\xe6\x88\x98\xe6\x96\x97\xe7\x8a\xb6\xe6\x80\x81"/>\n\t\t\t\t\t<uint name="\xe9\x9d\x9e\xe9\x9a\x90\xe8\x97\x8f\xe5\x9c\xa8\xe8\x8d\x89\xe4\xb8\x9b"/>\n\t\t\t\t\t<uint name="\xe9\x9a\x90\xe8\x97\x8f\xe5\x9c\xa8\xe8\x8d\x89\xe4\xb8\x9b"/>\n\t\t\t\t</Enum>\n\t\t\t\t<bool name="bExcludeSpecialActor"TPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00J\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xe3\x00\x00\x00\x02\x00\x00\x00\x92\x00\x00\x00\x06\x00\x00\x00v1\x80\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringR\x00\x00\x00\x05\x00\x00\x00Vprefab_characters/Prefab_Soldier/New_Truck/skill/monster_atk_bullet_noaoe\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00=\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xd6\x00\x00\x00\x02\x00\x00\x00\x85\x00\x00\x00\x06\x00\x00\x00v1s\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringE\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Soldier/New_MeleeSoldier/skill/A1E1\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00C\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xdc\x00\x00\x00\x02\x00\x00\x00\x8b\x00\x00\x00\x06\x00\x00\x00v1y\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringK\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Soldier/New_MeleeSoldier/skill/makeDamage\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00\x9a\x01\x00\x00\x0c\x00\x00\x00\x00\x05\x00\x00\x00Vprefab_skill_effects/common_effects/allhero_jiaxue_01\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V4\x04\x00\x00\x00\x04\x00\x00\x00>\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xd7\x00\x00\x00\x02\x00\x00\x00\x86\x00\x00\x00\x06\x00\x00\x00v1t\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringF\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Hero/526_Summoner/5261_Summoner_LOD1\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00<\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xd5\x00\x00\x00\x02\x00\x00\x00\x84\x00\x00\x00\x06\x00\x00\x00v1r\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringD\x00\x00\x00\x05\x00\x00\x00Vprefab_skill_effects/hero_skill_effects/526_Summoner/Birth1\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00H\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xe1\x00\x00\x00\x02\x00\x00\x00\x90\x00\x00\x00\x06\x00\x00\x00v1~\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringP\x00\x00\x00\x05\x00\x00\x00Vprefab_skill_effects/hero_skill_effects/526_Summoner/Summoner_pet_death\x04\x00\x00ram="false"/>\n\t\t\t\t<bool name="bFilterSameCamp" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bFilterDiffCamp" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bOnlySelf" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bOnlyHostHero" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bImmediateRevive" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<Enum name="attackType" value="0" refParamName="" useRefParam="false">\n\t\t\t\t\t<uint name="\xe6\x89\x80\xe6\x9c\x89\xe8\x8b\xb1\xe9\x9b\x84"/>\n\t\t\t\t\t<uint name="\xe8\xbf\x91\xe6\x88\x98\xe8\x8b\xb1\xe9\x9b\x84"/>\n\t\t\t\t\t<uint name="\xe8\xbf\x9c\xe7\xa8\x8b\xe8\x8b\xb1\xe9\x9b\x84"/>\n\t\t\t\t</Enum>\n\t\t\t\t<bool name="bSelectJob" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<Enum name="jobType" value="0" refParamName="" useRefParam="false">\n\t\t\t\t\t<uint name="N/A"/>\n\t\t\t\t\t<uint name="\xe5\x9d\xa6\xe5\x85\x8b"/>\n\t\t\t\t\t<uint name="\xe6\x88\x98\xe5\xa3\xab"/>\n\t\t\t\t\t<uint name="\xe5\x88\xba\xe5\xae\xa2"/>\n\t\t\t\t\t<uint name="\xe6\xb3\x95\xe5\xb8\x88"/>\n\t\t\t\t\t<uint name="\xe5\xb0\x84\xe6\x89\x8b"/>\n\t\t\t\t\t<uint name="\xe8\xbe\x85\xe5\x8a\xa9"/>\n\t\t\t\t\t<uint name=""/>\n\t\t\t\t</Enum>\n\t\t\t\t<bool name="bFilterGrouped" val1_Bright_Show3\x04\x00\x00\x00\x04\x00\x00\x00\xf7\x01\x00\x00\x17\x00\x00\x00ArtLobbyIdleShowLOD0\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTArr\x1b\x00\x00\x00\x08\x00\x00\x00TypeSystem.String[]\x04\x00\x00\x00\xa8\x01\x00\x00\x03\x00\x00\x00\x8c\x00\x00\x00\x0b\x00\x00\x00Elementu\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringG\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Hero/540_Bright/5401_Bright_idleShow1\x04\x00\x00\x00\x04\x00\x00\x00\x8c\x00\x00\x00\x0b\x00\x00\x00Elementu\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringG\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Hero/540_Bright/5401_Bright_idleShow2\x04\x00\x00\x00\x04\x00\x00\x00\x88\x00\x00\x00\x0b\x00\x00\x00Elementq\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringC\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Hero/540_Bright/5401_Bright_Show3\x04\x00\x00\x00\x04\x00\x00\x00\x95\x00\x00\x00\x1a\x00\x00\x00ArtSkinLobbyShowCamerao\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringA\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Hero/540_Bright/5401_Bright_Cam\x04\x00\x00\x00\x04\x00\x00\x00\x0e\x18\x00\x00\x0e\x00\x00\x00SkinPrefabG\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTArr2\x00\x00\x00\x08\x00\x00\x00TypeAssets.Scripts.GameLogic.SkinElement[]\x04\x00\x00\x00\xb1\x17\x00\x00\x03\x00\x00\x00\xc2\x07\x00\x00\x0b\x00\x00\x00ElementE\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom0\x00\x00\x00\x08\x00\x00\x00TypeAssets.Scripts.GameLogic.SkinElement\x04\x00\x00\x00j\x07\x00\x00\x06\x00\x00\x00\xe9\x01\x00\x00\x14\x00\x00\x00ArtSkinPrefabLOD0\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTArr\x1b\x00\x00\x00\x08\x00\x00\x00TypeSystem.String[]\x04\x00\x00\x00\x9d\x01\x00\x00\x03\x00\x00\x00\x87\x00\x00\x00\x0b\x00\x00\x00Elementp\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringB\x00\x00\x00\x05\x00\x00\x000986.wem\x007\x00\x00\x00\xe2\x00\x00\x00\x03\x00\x00\x00+\x00\x00\x00Sound/Android/Chinese(Taiwan)/97838123.wem\x008\x00\x00\x00\xe3\x00\x00\x00\x03\x00\x00\x00,\x00\x00\x00Sound/Android/Chinese(Taiwan)/987101814.wem\x008\x00\x00\x00\xe4\x00\x00\x00\x03\x00\x00\x00,\x00\x00\x00Sound/Android/Chinese(Taiwan)/994406221.wem\x008\x00\x00\x00\xe5\x00\x00\x00\x03\x00\x00\x00,\x00\x00\x00Sound/Android/Chinese(Taiwan)/995073947.wem\x008\x00\x00\x00\xe6\x00\x00\x00\x03\x00\x00\x00,\x00\x00\x00Sound/Android/Chinese(Taiwan)/995257090.wem\x00$\x00\x00\x00\xe7\x00\x00\x00\x04\x00\x00\x00\x18\x00\x00\x00AssetBundle/Show/BG/*.*\x00E\x00\x00\x00\xe8\x00\x00\x00\x01\x00\x00\x009\x00\x00\x00AssetBundle/Show/Hero/133_DiRenJie_show_base.assetbundle\x00A\x00\x00\x00\xe9\x00\x00\x00\x03\x00\x00\x005\x00\x00\x00Sound/Android/Chinese(Taiwan)/Hero_DiRenJie_Show.bnk\x00+\x00\x00\x00\xea\x00\x00\x00\x05\x00\x00\x00\x1f\x00\x00\x00AssetBundle/Modules/Soccer/*.*\x00-\x00\x00\x00\xeb\x00\x00\x00\x05\x00\x00\x00!\x00\x00\x00AssetBundle/Modules/FiveCamp/*.*\x00/\x00\x00\x00\xec\x00\x00\x00\x03\x00\x00\x00#\x00\x00\x00Sound/Android/Hero_Zhaoyun_SFX.bnk\x00>\x00\x00\x00\xed\x00\x00\x00\x03\x00\x00\x002\x00\x00\x00Sound/Android/Chinese(Taiwan)/Hero_Zhaoyun_VO.bnk\x00/\x00\x00\x00\xee\x00\x00\x00\x03\x00\x00\x00#\x00\x00\x00Sound/Android/Hero_XiangYu_SFX.bnk\x00>\x00\x00\x00\xef\x00\x00\x00\x03\x00\x00\x002\x00\x00\x00Sound/Android/Chinese(Taiwan)/Hero_XiangYu_VO.bnk\x003\x00\x00\x00\xf0\x00\x00\x00\x03\x00\x00\x00\'\x00\x00\x00Sound/Android/Hero_WangZhaoJun_SFX.bnk\x00B\x00\x00\x00\xf1\x00\x00\x00\x03\x00\x00\x006\x00\x00\x00Sound/Android/Chinese(Taiwan)/Hero_WangZhaoJun_VO.bnk\x00?\x00\x00\x00\xf2\x00\x00\x00\x03\x00\x00\x003\x00\x00\x00Sound/Android/Chinese(Taiwan)/Hero_LiuShan_SFX.bnk\x00>\x00\x00\x00\xf3\x00\x00\x00\x03\x00\x00\x00useRefParam="false"/>\n\t\t\t\t<String name="endClipName" value="" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bPlayEndClipName" value="false" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="ChangeSkillTriggerTick0" eventType="ChangeSkillTriggerTick" guid="7e6b69c3-4a8c-40e5-bbc7-971898233929" enabled="true" useRefParam="false" refParamName="" r="0.800" g="1.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Event eventName="ChangeSkillTriggerTick" time="0.000" isDuration="false">\n\t\t\t\t<TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bCurrentSkill" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<Enum name="slotType" value="0" refParamName="" useRefParam="false">\n\t\t\t\t\t<uint name="\xe6\x99\xae\xe9\x80\x9a"/>\n\t\t\t\t\t<uint name="\xe6\x8a\x80\xe8\x83\xbd1"/>\n\t\t\t\t\t<uint name="\xe6\x8a\x80\xe8\x83\xbd2"/>\n\t\t\t\t\t<uint name="\xe6\x8a\x80\xe8\x83\xbd3"/>\n\t\t\t\t\t<uint name="\xe6\x8a\x80\xe8\x83\xbd4"/>\n\t\t\t\t</Enum>\n\t\t\t\t<int name="effectTime" e="\xe4\xb8\x8d\xe6\x89\x93\xe6\x96\xad"/>\n\t\t\t\t\t<uint name="\xe5\xbb\xb6\xe8\xbf\x9f\xe6\x89\x93\xe6\x96\xad"/>\n\t\t\t\t\t<uint name="\xe5\xbc\xba\xe5\x88\xb6\xe6\x89\x93\xe6\x96\xad"/>\n\t\t\t\t</Enum>\n\t\t\t\t<bool name="interuptAutoAttack" value="false" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="TriggerParticleTick0" eventType="TriggerParticleTick" guid="a66c0c5d-659b-4258-b6f7-6630f5046041" enabled="true" useRefParam="false" refParamName="" r="0.000" g="1.000" b="0.117" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Event eventName="TriggerParticleTick" time="0.000" isDuration="false">\n\t\t\t\t<TemplateObject name="targetId" objectName="None" id="-1" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<TemplateObject name="objectSpaceId" objectName="taMSES\x07\x00\x00\x00}\x00\x00\x00f\x00\x00\x00aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00UTF-8\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00e0a70c7ddff5db1861c7359c802ff1eb\x00\x00\x00\x00\x8c\x00\x00\x00\x00\x00\x00\x00y\x00\x00\x00\x01\x00\x00\x00\x01\x01\x14\x00\x00\x00BB2CD71CABB8E0D8_##\x00=\x00\x00\x00UGUI/Particle/UI_MapCircle_effect/UI_MapCircle_effect_Yellow\x00\x14\x00\x00\x008574E33444BD2708_##\x00\x01\x00y\x00\x00\x00\x02\x00\x00\x00\x01\x01\x14\x00\x00\x00033F49AD5A74\x00\x08\x00\x00\x00TypeSystem.StringQ\x00\x00\x00\x05\x00\x00\x00Vprefab_skill_effects/hero_skill_effects/167_wukong/wukong_attack_spell02\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00K\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xe4\x00\x00\x00\x02\x00\x00\x00\x93\x00\x00\x00\x06\x00\x00\x00v1\x81\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringS\x00\x00\x00\x05\x00\x00\x00Vprefab_skill_effects/hero_skill_effects/167_wukong/wukong_attack_spell02_1\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00G\x03\x00\x00\x1d\x00\x00\x00hurtParticlesInFirstLayerw\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCusb\x00\x00\x00\x08\x00\x00\x00TypeSystem.Collections.Generic.List`1[AssetRefAnalyser.Pair`2[System.String,System.Int32]]\x04\x00\x00\x00\xab\x02\x00\x00\x02\x00\x00\x00Q\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xea\x00\x00\x00\x02\x00\x00\x00\x99\x00\x00\x00\x06\x00\x00\x00v1\x87\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringY\x00\x00\x00\x05\x00\x00\x00Vprefab_skill_effects/tongyong_effects/tongyong_hurt/born_back_reborn/chusheng_01\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00R\x01\x00\x00\x0b\x00\x00\x00uncInstant0" eventType="SkillFuncInstant" guid="8d09eb2f-50ed-4358-a741-27ca7e1a94dd" enabled="true" useRefParam="false" refParamName="" r="1.000" g="0.000" b="0.667" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Event eventName="SkillFuncInstant" time="0.000" isDuration="false">\n\t\t\t\t<Enum name="SkillFuncType" value="0" refParamName="" useRefParam="false">\n\t\t\t\t\t<uint name="\xe7\x89\xa9\xe7\x90\x86\xe4\xbc\xa4\xe5\xae\xb3"/>\n\t\t\t\t\t<uint name="\xe6\xb3\x95\xe6\x9c\xaf\xe4\xbc\xa4\xe5\xae\xb3"/>\n\t\t\t\t\t<uint name="\xe7\x9c\x9f\xe5\xae\x9e\xe4\xbc\xa4\xe5\xae\xb3"/>\n\t\t\t\t\t<uint name="\xe5\x9b\x9e\xe5\xa4\x8d\xe7\x94\x9f\xe5\x91\xbd\xe5\x80\xbc"/>\n\t\t\t\t\t<uint name="\xe5\xa2\x9e\xe5\x8a\xa0\xe6\x94\xbb\xe5\x87\xbb\xe9\x80\x9f\xe5\xba\xa6"/>\n\t\t\t\t\t<uint name="\xe5\x87\x8f\xe5\xb0\x91\xe6\x94\xbb\xe5\x87\xbb\xe9\x80\x9f\xe5\xba\xa6"/>\n\t\t\t\t\t<uint name="\xe5\xa2\x9e\xe5\x8a\xa0\xe7\xa7\xbb\xe5\x8a\xa8\xe9\x80\x9f\xe5\xba\xa6"/>\n\t\t\t\t\t<uint name="\xe5\x87\x8f\xe5\xb0\x91\xe7\xa7\xbb\xe5\x8a\xa8\xe9\x80\x9f\xe5\xba\xa6"/>\n\t\t\t\t\t<uint name="\xe6\x8f\x90\xe9\xab\x98\xe6\x94\xbb\xe5\x87\xbb\xe5\x8a\x9b"/>\n\t\t\t\t\t<uint name="\xe9\x99\x8d\xe4\xbd\x8e\xe6\x94\xbb\xe5\x87\xbb\xe5\x8a\x9b"/>\n\t\t\t\t\t<uint name="\xe5\x90\xb8\xe8\xa1\x80"/>\n\t\t\t\t</Enum>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="ForbidAbilityDuration12" eventType="ForbidAbilityDuration" guid="ae7adc4b-a73f-4229-a4f1-dd860c67f460" enabled="true" useRefParam="false" refParamName="" r="1.000" g="0.117" b="0tion" x="0" y="0" z="1500" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bHeroEffect" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bUseIndicatorDir" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="modifyDirection" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<Enum name="modifyDirUsage" value="0" refParamName="" useRefParam="false">\n\t\t\t\t\t<uint name="\xe5\xbd\x93[\xe5\x8f\x82\xe8\x80\x83\xe5\xaf\xb9\xe8\xb1\xa1]\xe6\x9c\x89\xe5\x80\xbc\xe6\x97\xb6\xe4\xb8\x8d\xe4\xbd\xbf\xe7\x94\xa8"/>\n\t\t\t\t\t<uint name="\xe4\xbd\x9c\xe4\xb8\xba\xe6\x9c\xac\xe7\x89\xa9\xe4\xbd\x93\xe6\x9c\x9d\xe5\x90\x91"/>\n\t\t\t\t\t<uint name="\xe6\x9c\xac\xe7\x89\xa9\xe4\xbd\x93\xe6\x9c\x9d\xe5\x90\x91\xe5\xae\x83"/>\n\t\t\t\t\t<uint name=""/>\n\t\t\t\t</Enum>\n\t\t\t\t<Vector3i name="direction" x="0" y="0" z="0" refParamName="targetdir" useRefParam="true"/>\n\t\t\t\t<bool name="bRotation" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="yRotation" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bUseRecordPos" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bUseRecordDir" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bChangeMaterialWithParent" vaorceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Event eventName="SetCollisionTick" time="0.180" isDuration="false">\n\t\t\t\t<TemplateObject name="targetId" objectName="bullet" id="2" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<Enum name="type" value="0" refParamName="" useRefParam="false">\n\t\t\t\t\t<uint name="BOX"/>\n\t\t\t\t\t<uint name="SPHERE"/>\n\t\t\t\t\t<uint name="CYLINDERSECTOR"/>\n\t\t\t\t</Enum>\n\t\t\t\t<bool name="bIsBlockMonsterType" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bIsBlockSoliderLine" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bIsBlockJungleMonster" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bIsBlockSoliderType" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bIsBlockPet" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<Enum name="blockCampType" value="0" refParamName="" useRefParam="false">\n\t\t\t\t\t<uint name="\xe9\x98\xbb\xe6\x8c\xa1\xe6\x95\x8c\xe5\xaf\xb9\xe9\x98\xb5\xe8\x90\xa5"/>\n\t\t\t\t\t<uint name="\xe9\x98\xbb\xe6\x8c\xa1\xe8\x87\xaa\xe5\xb7\xb1\xe9\x98\xb5\xe8\x90\xa5"22C6_##\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x05\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00e2\x00\x00f2\x00\x00g2\x00\x00h2\x00\x00i2\x00\x00j2\x00\x00k2\x00\x00l2\x00\x00m2\x00\x00n2\x00\x00\xe88\x01\x00\x02\x00\x00\x00x\x05\x00\x00\x14\x05\x00\x00\n\x05\x00\x00\x92\x04\x00\x00\n\x05\x00\x00\x92\x04\x00\x00\x1e\x05\x00\x00\x92\x04\x00\x00x\x05\x00\x00\xe2\x04\x00\x00x\x05\x00\x00\x14\x05\x00\x00\x92\x04\x00\x00x\x05\x00\x00\x05\x00\x00\x00\x97\x04\x00\x00\x82\x00\x00\x00\x01\x00\x00\x00\x14\x00\x00\x00E7CA65090D658757_##\x00\x0e\x00\x00\x00GongBenWuZang\x00\x01\x14\x00\x00\x00C2F5E48F7D5C72F0_##\x00\x07\x00\x00\x00301300\x00L\x00\x00\x00Prefab_Characters/Prefab_Hero/130_GongBenWuZang/130_GongBenWuZang_actorinfo\x00\x01\x00\x00\x00\x01X\x1b\x00\x00\xd7\r\x00\x00=\x00\x00\x00\xaaG\x00\x00\xaa\x00\x00\x00\x00\x00\x00\x00\x89\x00\x00\x00P\x00\x00\x00\xd8\x0e\x00\x00\xc0\xc6-\x00\x00\x00\x00\x00\x00\x00\x00\x00\x10\'\x00\x00\xc0\xc6-\x00(\x17\x02\x00\x00\x00\x00\x00`[\x03\x00X\x0f\x02\x00\xd32\x00\x00\x00\x00\x00\x00\xc82\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\xd22\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\xdc2\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\xe62\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x90_\x01\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x01\x00\x00\x00\x02\x01\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x04\x00\x00\x00\x06\x00\x00\x00\x08\x00\x00\x00\x06\x00\x00\x00\x02\x03\x01\x00\x00\x00\x00\x00\x00\x00\x01\x00\x14\x00\x00\x004744E357C306D3C2_##\x00\x01\x11\x00\x00\x00\x19\x00\x00\x00WrapperAI/Hero/HeroLowAI\x00\x1c\x00\x00\x00WrapperAI/Hero/HeroSimpleAI\x00 \x00\x00\x00WrapperAI/Hero/HeroCommonAutoAI\x00 \x00\x00\x00WrapperAI/Hero/HeroCommonAutoAI\x00 \x00\x00\x00WrapperAI/Hero/HeroWarmSimpleAI\x00 \x00\x00\x00WrapperAI/Hero/HeroWarmNormalAI\x00"\x00\x00\x00WrapperAI/Hero/HeroFiveCampSimple\x00\x02\x00\x00\x000\x00\x00\x00\x00\x00\x00\x00\x00\x00\x14\x00\x00\x00BB3239B9CC0563BF_##\x00\x02\x00\x00\x00\x96\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x14\x00\x00\x00200065368D0DBAAB_##\x00\x19\x00\x00\x00Play_bobao_gongbenwuzang\x00\x01\x00\x00\x002\x00\x00\x00Prefab_Characters/Prefab_Hero/commonresource/Born\x007\x00\x00\x00PrZ\xf9\xd8O\xb7F\x1bLuaS\x01\x19\x93\r\n\x1a\n\x04\x04\x08\x08xV\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00(w@\x01<@Assets/Prefabs/Lua/AOV/MagicLab/MagicLabRewardItemView.lua\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x03\x14\x00\x00\x00\x03\x00@\x00N@\x00\x00\x83\x80@\x00\x93\xc0@\x01\x04\x80\x80\x01C\x00A\x00\x8e@\x01\x00D\x80\x00\x01\x8c\x00\x00\x00\x07\x80\x00\x83\x8c@\x00\x00\x07\x80\x80\x83\x8c\x80\x00\x00\x07\x80\x00\x84\x8c\xc0\x00\x00\x07\x80\x80\x84\x8c\x00\x01\x00\x07\x80\x00\x85\x0b\x00\x00\x01\x0b\x00\x80\x00\x0b\x00\x00\x00\x04\x06Class\x04\x17MagicLabRewardItemView\x04\x02N\x04\x0bCUILuaView\x04\x08require\x04\x19AOV.MagicLab.MagicLabSys\x04\x0edocumentation\x04\rOnViewInited\x04\x08Refresh\x04\nSetCDNPic\x04\nItemClick\x01\x00\x00\x00\x01\x00\x05\x00\x00\x00\x00\x06\x00\x00\x00\r\x00\x00\x00\x01\x00\x02\x17\x00\x00\x00\x0b\x00\x80\x00C@@\x00S\x80\xc0\x00S\xc0\xc0\x00S\x00\xc1\x00S@\xc1\x00\x07@\x00\x80C@@\x00S\x80\xc0\x00S\xc0\xc0\x00S\x00\xc1\x00S\xc0\xc1\x00\x07@\x00\x83C@@\x00S@\xc2\x00\x07@\x00\x84C@@\x00S\x80\xc0\x00S\xc0\xc0\x00S\x00\xc1\x00S\xc0\xc2\x00\x07@\x00\x85\x0b\x00\x80\x00\x0c\x00\x00\x00\x04\x0cListElement\x04\x03CS\x04\x07Assets\x04\x08Scripts\x04\x03UI\x04\x15CUIListElementScript\x04\x07CDNpic\x04\x10CDNPicComponent\x04\x08BoxText\x04\x06Text2\x04\x0bClickEvent\x04\x0fCUIEventScript\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x17\x00\x00\x00\x08\x00\x00\x00\t\x00\x00\x00\t\x00\x00\x00\t\x00\x00\x00\t\x00\x00\x00\t\x00\x00\x00\t\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x0b\x00\x00\x00\x0b\x00\x00\x00\x0b\x00\x00\x00\x0c\x00\x00\x00\x0c\x00\x00\x00\x0c\x00\x00\x00\x0c\x00\x00\x00\x0c\x00\x00\x00\x0c\x00\x00\x00\r\x00\x00\x00\x01\x00\x00\x00\x05self\x00\x00\x00\x00\x17\x00\x00\x00\x01\x00\x00\x00\x05_ENV\x00\x0f\x00\x00\x00\x17\x00\x00\x00\x01\x00\x05\r\x00\x00\x00\x07@@\x80S\x80@\x00\x8c\x00\x00\x00G\x80\x80\x81S\x00A\x00l@\xc1\x00\xc3\x80A\x00\x03\xc1A\x00\x13\x01B\x02\xc4\x00\x00\x01D\x80\x00\x00G\x80\xc2\x84\x0b\x00\x80\x00\x0b\x00\x00\x00\x04\x06BoxID\x13\xff\xff\xff\xff\xff\xff\xff\xff\x04\x0bClickEvent\x04\x08onClick\x04\x0cListElement\x04\rGetComponent\x04\x07typeof\x04\x02N\x04\x0fCUIEventScript\x04\x08enabled\x01\x00\x01\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x12\x00\x00\x00\x14\x00\x00\x00\x00\x00\x02\x04\x00\x00\x00\x05\x00\x00\x00,\x00@\x00\x04@\x00\x01\x0b\x00\x80\x00\x01\x00\x00\x00\x04\nItemClick\x01\x00\x00\x00\x01\x00\x00\x00\x00\x00\x04\x00\x00\x00\x13\x00\x00\x00\x13\x00\x00\x00\x13\x00\x00\x00\x14\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x05self\r\x00\x00\x00\x10\x00\x00\x00\x12\x00\x00\x00\x14\x00\x00\x00\x14\x00\x00\x00\x16\x00\x00\x00\x16\x00\x00\x00name="_TargetPos" x="0" y="0" z="0" refParamName="" useRefParam="false"/>\n\t</RefParamList>\n\t<Action tag="" length="1.000" loop="false">\n\t\t<Track trackName="SpawnBulletTick0" eventType="SpawnBulletTick" guid="6c8555eb-3d65-40dc-b96b-22085a7b349f" enabled="true" refParamName="" useRefParam="false" r="1.000" g="0.000" b="0.MSES\x07\x00\x00\x00\x18\x00\x00\x00\t\x00\x00\x00aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00UTF-8\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00f36f7a0cf63b751b43487af3ac37a561\x00\x00\x00\x00\x8c\x00\x00\x00\x00\x00\x00\x00\x14\x00\x00\x00\x01\x00\x00\x00\x05\x00\x00\x00\x00\x00\x00\x00\x00\x00HB\x00\x00\xc8B\x14\x00\x00\x00\x05\x00\x00\x00\n\x00\x00\x00\x00\x00\x00\x00\x00\x00\xa0A\x00\x00HB\x14\x00\x00\x00\n\x00\x00\x00\x14\x00\x00\x00\x00\x00\x00\x00\x00\x00 A\x00\x00\xf0A\x14\x00\x00\x00\x14\x00\x00\x002\x00\x00\x00\x00\x00\x00\x00\x00\x00\xa0@\x00\x00 A\x14\x00\x00\x002\x00\x00\x00d\x00\x00\x00\x00\x00\x00\x00\x00\x00\x80?\x00\x00\xa0@\x14\x00\x00\x00d\x00\x00\x00\xf4\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x80?\x14\x00\x00\x00\xf4\x01\x00\x00\xe8\x03\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xcd\xcc\xcc=\x14\x00\x00\x00\xe8\x03\x00\x00\x88\x13\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\n\xd7\xa3=\x14\x00\x00\x00\x88\x13\x00\x00\x10\'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xcd\xccL=MSES\x07\x00\x00\x00^\x00\x00\x00\x06\x01\x00\x00aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00UTF-8\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00ea39319bc554c025c5f107f401c732b8\x00\x00\x00\x00\x8c\x00\x00\x00\x00\x00\x00\x00L\x00\x00\x00e\x00\x00\x00\x14\x00\x00\x00C235D3F892E815B5_##\x00\x14\x00\x00\x006E67E299EE10381A_##\x00\n\x00\x00\x00touxiang1\x00\x01\x01\x01\x00\x00\x00\x00\x00\x01\x01L\x00\x00\x00f\x00\x00\x00\x14\x00\x00\x008BD1A0FD4DFCA919_##\x00\x14\x00\x00\x005696820E83B5B08F_##\x00\n\x00\x00\x00touxiang2\x00\x01\x01\x01\x00\x00\x00\x00\x00\x01\x01L\x00\x00\x00g\x00\x00\x00\x14\x00\x00\x007B989B6E5EDFA305_##\x00\x14\x00\x00\x00498F4E0296"" useRefParam="false"/>\n\t\t\t\t<bool name="bFilterHeroPet" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bFilterDeadControlHero" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bFilterCurrentTarget" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bFilterMoveDirection" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="Angle" value="-1" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bOnlyOneKillActor" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bOnlyBigMonster" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bOnlyMe" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bOnlyBullet" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<TemplateObject name="bulletID" objectName="None" id="-1" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bFilterCantAttack" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bFilterSpecialType1" valu\x00\x00\x00\x04\x00\x00\x00\x91\x00\x00\x00\x0b\x00\x00\x00Elementz\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringL\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Hero/153_LanLingWang/1533_LanLingWang_LOD3\x04\x00\x00\x00\x04\x00\x00\x007\x01\x00\x00\x17\x00\x00\x00ArtSkinLobbyShowLOD0\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTArr\x1b\x00\x00\x00\x08\x00\x00\x00TypeSystem.String[]\x04\x00\x00\x00\xe8\x00\x00\x00\x02\x00\x00\x00\x92\x00\x00\x00\x0b\x00\x00\x00Element{\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringM\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Hero/153_LanLingWang/1533_LanLingWang_Show1\x04\x00\x00\x00\x04\x00\x00\x00N\x00\x00\x00\x0b\x00\x00\x00Element7\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.String\t\x00\x00\x00\x05\x00\x00\x00V\x04\x00\x00\x00\x04\x00\x00\x00]\x00\x00\x00\x1a\x00\x00\x00ArtSkinLobbyShowCamera7\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.String\t\x00\x00\x00\x05\x00\x00\x00V\x04\x00\x00\x00\x04\x00\x00\x00R\x00\x00\x00\x0f\x00\x00\x00SavedSkinId7\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V0\x04\x00\x00\x00\x04\x00\x00\x00W\x00\x00\x00\x11\x00\x00\x00CrossFadeTime:\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.Single\x0c\x00\x00\x00\x05\x00\x00\x00V0.3\x04\x00\x00\x00\x04\x00\x00\x00#\x04\x00\x00\x10\x00\x00\x00TransConfigsK\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTArr6\x00\x00\x00\x08\x00\x00\x00TypeAssets.Scripts.GameLogic.TransformConfig[]\x04\x00\x00\x00\xc0\x03\x00\x00\x02\x00\x00\x00\xda\x01\x00\x00\x0b\x00\x00\x00ElementI\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom4\x00\x00\x00\x08\x00\x00\x00TypeAssets.Scripts.GameLogic.TransformConfig\x04\x00\x00\x00~\x01\x00\x00\x02\x00\x00\x00)\x01\x00\x00\n\x00\x00\x00Offset4\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom\x1f\x00\x00\x00\x08\x00\x00\x00TypeUnityEngine.Vector3\x04\x00\x00\x00\xe3\x00\x00\x00\x03\x00\x00\x00I\x00\x00\x00\x05\x00\x00\x00x8\x00\x00\x00\x03 r="0.100" g="1.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Condition id="3" guid="09805859-49f5-4ed0-8a41-b9b2b75ce864" status="true"/>\n\t\t\t<Event eventName="StopTrack" time="0.000" isDuration="false">\n\t\t\t\t<TrackObject name="trackId" id="0" guid="c890e4ed-8300-4e21-8d66-757283ec3cc0" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="StopTrack5" eventType="StopTrack" guid="b3cfc329-c442-4487-ab73-1d5ffcf3a8d7" enabled="true" useRefParam="false" refParamName="" r="0.000" g="1.000" b="0.133" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Condition id="3" guid="09805859-49f5-4ed0-8a41-b9b2b75ce864" status="true"/>\n\t\t\t<Event eventName="StopTrack" time="0.000" isDuration="false">\n\t\t\t\t<TrackObject name="trackId" id="2" guid="d1939f1f-84aa-46f2-9322-abcc2231ad1a" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t</Action>\n</Project>PK\x03\x04\n\x00\x00\x00\x00\x00\x00\x00!\x00\x120X\xbc\xa5S\x00\x00\xa5S\x00\x00#\x00\x00\x00196_Elsu/skill/AfterLastEvent="true">\n\t\t\t<Event eventName="HitTriggerTick" time="0.000" isDuration="false">\n\t\t\t\t<TemplateObject name="targetId" objectName="\xe6\x94\xbb\xe5\x87\xbb\xe8\x80\x85" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<TemplateObject name="hitTargetId" objectName="None" id="-1" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bInheritRefParams" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<TemplateObject name="triggerId" objectName="None" id="-1" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bulletHit" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<TemplateObject name="victimId" objectName="None" id="-1" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="lastHit" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bSkillCombineChoose" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="SelfSkillCombineID_1" value="1841001" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="SelfSkillCombineID_2" val\t<Vector3i name="offsetDir" x="0" y="0" z="0" refParamName="_TargetDir" useRefParam="true"/>\n\t\t\t\t<Enum name="hitPoint" value="0" refParamName="" useRefParam="false">\n\t\t\t\t\t<uint name="\xe8\x83\xb8\xe9\x83\xa8"/>\n\t\t\t\t\t<uint name="\xe5\xa4\xb4\xe9\x83\xa8"/>\n\t\t\t\t</Enum>\n\t\t\t\t<Enum name="MoveType" value="2" refParamName="" useRefParam="false">\n\t\t\t\t\t<uint name="\xe6\x8c\x87\xe5\xae\x9a\xe7\x9b\xae\xe6\xa0\x87"/>\n\t\t\t\t\t<uint name="\xe6\x8c\x87\xe5\xae\x9a\xe4\xbd\x8d\xe7\xbd\xae"/>\n\t\t\t\t\t<uint name="\xe6\x8c\x87\xe5\xae\x9a\xe6\x9c\x9d\xe5\x90\x91"/>\n\t\t\t\t</Enum>\n\t\t\t\t<int name="distance" value="5000" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="velocity" value="18000" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="gravity" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bMoveRotate" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bAdjustSpeed" value="false" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="HitTriggerDuration0" eventType="HitTriggerDuration" guid="1e0b1d40-f329-4718-b4d0-d5c0caaaa1e4" enabled="true" lod="0" useRefParam="false" refParamName="" r="1.000" g="0.233" b="me="checkNoMove" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="clearCacheMoveWhenEntering" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="clearCacheMoveWhenLeaving" value="false" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="PlayAnimDuration0" eventType="PlayAnimDuration" guid="9d243092-f160-4189-a9da-f132595032c9" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.650" b="1.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Event eventName="PlayAnimDuration" time="0.000" length="1.267" isDuration="true">\n\t\t\t\t<TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<String name="clipName" value="Atk1" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bDontReplaceSameAnim" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="layer" value="1" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="subLayer" .Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00I\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xe2\x00\x00\x00\x02\x00\x00\x00\x91\x00\x00\x00\x06\x00\x00\x00v1\x7f\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringQ\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Soldier/New_MeleeSoldier/skill/AutoChess/acA1E1\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00O\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xe8\x00\x00\x00\x02\x00\x00\x00\x97\x00\x00\x00\x06\x00\x00\x00v1\x85\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringW\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Soldier/New_MeleeSoldier/skill/AutoChess/acmakeDamage\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00\x9b\x01\x00\x00\x0c\x00\x00\x00skillIDsw\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCusb\x00\x00\x00\x08\x00\x00\x00TypeSystem.Collections.Generic.List`1[AssetRefAnalyser.Pair`2[System.UInt32,System.Int32]]\x04\x00\x00\x00\x10\x01\x00\x00\x01\x00\x00\x00\x08\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.UInt32,System.Int32]\x04\x00\x00\x00\xa1\x00\x00\x00\x02\x00\x00\x00P\x00\x00\x00\x06\x00\x00\x00v1>\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.UInt32\x10\x00\x00\x00\x05\x00\x00\x00V6710002\x04\x00\x00\x00\x04\x004_##\x00>\x00\x00\x00\x1e\x00\x00\x00\t\x00\x00\x00\x00<\x00\x00\x00{"ContentUrl":"","actions":[{"name":"OpenForm","Form":63}]}\x00\n\x00\x00\x00y\x00\x00\x00\x02\x00\x00\x00\xd0\x00\x00\x00\x02\x00\x00\x00\x01\x00\x00\x00\x14\x00\x00\x002B5B6A1F7A9007E5_##\x00?\x00\x00\x00$\x00\x00\x00\t\x00\x00\x00\x00<\x00\x00\x00{"ContentUrl":"","actions":[{"name":"OpenForm","Form":63}]}\x00\n\x00\x00\x00>\x00\x00\x00\x02\x00\x00\x00\xd1\x00\x00\x00\x02\x00\x00\x00\x01\x00\x00\x00\x14\x00\x00\x00EE2974C205C472E7_##\x00\x01\x00\x00\x00\x03\x00\x00\x00\x01\x00\x00\x00\x01\x01\x00\x00\x00\x00\n\x00\x00\x00y\x00\x00\x00\x02\x00\x00\x00\xd2\x00\x00\x00\x02\x00\x00\x00\x01\x00\x00\x00\x14\x00\x00\x002521BBD3EE0BDF80_##\x00<\x00\x00\x00\x06\x00\x00\x00\x01\x00\x00\x00\x01<\x00\x00\x00{"ContentUrl":"","actions":[{"name":"OpenForm","Form":68}]}\x00\n\x00\x00\x00>\x00\x00\x00\x02\x00\x00\x00\xd3\x00\x00\x00\x02\x00\x00\x00\x01\x00\x00\x00\x14\x00\x00\x00BDB77D73EF3CDFB6_##\x00\x03\x00\x00\x00\x03\x00\x00\x00\x01\x00\x00\x00\x01\x01\x00\x00\x00\x00\n\x00\x00\x00x\x00\x00\x00\x02\x00\x00\x00\xd4\x00\x00\x00\x02\x00\x00\x00\x01\x00\x00\x00\x14\x00\x00\x00898A75C147D555B3_##\x00\x06\x00\x00\x00\n\x00\x00\x00\x02\x00\x00\x00\x00;\x00\x00\x00{"ContentUrl":"","actions":[{"name":"OpenForm","Form":5}]}\x00\n\x00\x00\x00x\x00\x00\x00\x02\x00\x00\x00\xd5\x00\x00\x00\x02\x00\x00\x00\x02\x00\x00\x00\x14\x00\x00\x00FA3AF0603BDD9365_##\x00\x07\x00\x00\x00\x06\x00\x00\x00\x02\x00\x00\x00\x00;\x00\x00\x00{"ContentUrl":"","actions":[{"name":"OpenForm","Form":5}]}\x00x\x00\x00\x00x\x00\x00\x00\x02\x00\x00\x00\xd6\x00\x00\x00\x02\x00\x00\x00\x01\x00\x00\x00\x14\x00\x00\x0051ED5D030B64764D_##\x00\n\x00\x00\x00\t\x00\x00\x00\x03\x00\x00\x00\x00;\x00\x00\x00{"ContentUrl":"","actions":[{"name":"OpenForm","Form":5}]}\x00\n\x00\x00\x00x\x00\x00\x00\x02\x00\x00\x00\xd7\x00\x00\x00\x02\x00\x00\x00\x02\x00\x00\x00\x14\x00\x00\x00C50583CB6167E4E5_##\x00\x0b\x00\x00\x00\x05\x00\x00\x00\x03\x00\x00\x00\x00;\x00\x00\x00{"ContentUrl":"","actions":[{"name":"OpenForm","Form":5}]}\x00x\x00\x00\x00y\x00\x00\x00\x02\x00\x00\x00\xd8\x00\x00\x00\x02\x00\x00\x00\x01\x00\x00\x00\x14\x00\x00\x004721F4D35F33FCA5_##\x00\x0c\x00\x00\x00\x08\x00\x00\x00\x02\x00\x00\x00\x00<\x00\x00\xe6\x9c\xaf\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe5\xa2\x9e\xe5\x8a\xa0\xe6\xb3\x95\xe6\x9c\xaf\xe5\xbc\xba\xe5\xba\xa6\xe7\x8e\x87"/>\n\t\t\t\t\t<uint name="\xe6\xb3\x95\xe6\x9c\xaf\xe5\xbc\xba\xe5\xba\xa6\xe5\xa2\x9e\xe7\x9b\x8a\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe5\x9b\x9e\xe5\xa4\x8d\xe5\xa2\x9e\xe7\x9b\x8a\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe8\x84\xb1\xe7\xa6\xbb\xe6\x88\x98\xe6\x96\x97\xe6\x8f\x90\xe9\x80\x9f\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe6\x8a\xa4\xe7\x9b\xbe\xe5\x85\x8d\xe7\x96\xab\xe6\x8e\xa7\xe5\x88\xb6"/>\n\t\t\t\t\t<uint name="\xe6\x8a\xa4\xe7\x94\xb2\xe5\x87\x8f\xe4\xbc\xa4\xe7\x8e\x87"/>\n\t\t\t\t\t<uint name="\xe7\x94\x9f\xe5\x91\xbd\xe4\xbd\x8e\xe6\x97\xb6\xe9\xa2\x9d\xe5\xa4\x96\xe4\xbc\xa4\xe5\xae\xb3"/>\n\t\t\t\t\t<uint name="\xe8\x87\xb4\xe7\x9b\xb2"/>\n\t\t\t\t\t<uint name="\xe7\xa7\xbb\xe9\x99\xa4\xe6\x8a\x80\xe8\x83\xbd\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe5\x87\xbb\xe6\x9d\x80\xe9\x87\x91\xe5\xb8\x81\xe5\x8a\xa0\xe6\x88\x90\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe6\x8a\x80\xe8\x83\xbd\xe9\xa2\x9d\xe5\xa4\x96\xe4\xbc\xa4\xe5\xae\xb3\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe6\x94\xb9\xe5\x8f\x98\xe8\xa2\xab\xe5\x8a\xa8\xe6\x8a\x80\xe8\x83\xbd\xe5\x8f\x82\xe6\x95\xb0"/>\n\t\t\t\t\t<uint name="\xe6\x94\xb9\xe5\x8f\x98\xe7\x8b\x82\xe6\x84\x8f\xe5\x80\xbc"/>\n\t\t\t\t\t<uint name="\xe7\x8e\xb0\xe5\xbd\xa2\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t</Enum>\n\t\t\t</Event>\n\t\t</Track>\n\t</Action>\n</Project>\n\nPK\x03\x04\n\x00\x00\x00\x00\x00\x00\x00!\x00HF\xa6,D\x0e\x00\x00D\x0e\x00\x00+\x00\x00\x00177_ChengJiSiHan/skill/AutoChess/acA1E3.xml<?xml version="1.0" encoding="utf-8"?>\n<Project>\n\t<TemplateObjectList>\n\t\t<TemplateObject objectName="\xe6\x94\xbb\xe5\x87\xbb\xe8\x80\x85" id="0" isTemp="false"/>\n\t\t<TemplateObject objectName="target" id="1" isTemp="false"/>\n\t</TemplateObjectList>\n\t<RefParamList/>\n\t<Action tag="" length="0.300" loop="false">\n\t\t<Track trackName="SkillFuncDuratio-9322-abcc2231ad1a" enabled="true" refParamName="" useRefParam="false" r="0.000" g="1.000" b="0.833" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Event eventName="TriggerParticle" time="0.000" length="1.100" isDuration="true">\n\t\t\t\t<TemplateObject name="targetId" objectName="bullet1" id="3" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<TemplateObject name="objectSpaceId" objectName="None" id="-1" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<uint name="RefLiteBulletID" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n\t\t\t\t<String name="resourceName" value="prefab_skill_effects/hero_skill_effects/174_yuji/yuji_attack01_spell02" refParamName="" useRefParam="false"/>\n\t\t\t\t<String name="resourceName2" value="" refParamName="" useRefParam="false"/>\n\t\t\t\t<String name="resourceName3" value="" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="dontShowIfNoBindPoint" valtem.Int32]\x04\x00\x00\x00\xeb\x00\x00\x00\x02\x00\x00\x00\x9a\x00\x00\x00\x06\x00\x00\x00v1\x88\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringZ\x00\x00\x00\x05\x00\x00\x00Vprefab_skill_effects/tongyong_effects/tongyong_hurt/born_back_reborn/huijidi_dead\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00S\x0e\x00\x00\x19\x00\x00\x00particlesInOtherLayerw\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCusb\x00\x00\x00\x08\x00\x00\x00TypeSystem.Collections.Generic.List`1[AssetRefAnalyser.Pair`2[System.String,System.Int32]]\x04\x00\x00\x00\xbb\r\x00\x00\x0b\x00\x00\x00\x1f\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xb8\x00\x00\x00\x02\x00\x00\x00f\x00\x00\x00\x06\x00\x00\x00v1T\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.String&\x00\x00\x00\x05\x00\x00\x00Vprefab_characters/commonempty\x04\x00\x00\x00\x04\x00\x00\x00J\x00\x00\x00\x06\x00\x00\x00v28\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\x0b\x00\x00\x00\x05\x00\x00\x00V10\x04\x00\x00\x00\x04\x00\x00\x00@\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xd9\x00\x00\x00\x02\x00\x00\x00\x88\x00\x00\x00\x06\x00\x00\x00v1v\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringH\x00\x00\x00\x05\x00\x00\x00Vprefab_skill_effects/hero_skill_effects/109_daji/daji_attack_01\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V3\x04\x00\x00\x00\x04\x00\x00\x00A\x01\x00\x00\x0b\x00\x00\x00\n\t\t\t\t<bool name="forbidEnergyRecover" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="MoveIgnoreObstructArea" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forbidCollisionDetection" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="ImmuneSkillSelect" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bReplaceHPBarImmuneSelect" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forbidCallBoss" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forbidExtraBtnSlot1" value="false" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="SkillInputCacheDuration0" eventType="SkillInputCacheDuration" guid="43618e12-f288-4877-9d44-4cb1ef89f0a2" enabled="true" useRefParam="false" refParamName="" r="0.467" g="1.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Event eventName="SkillInputCacheDuration" time="0.000" length="0.333" isDur1200\x04\x00\x00\x00\x04\x00\x00\x00t\x00\x00\x00\x12\x00\x00\x00BtResourcePathV\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.String(\x00\x00\x00\x05\x00\x00\x00VWrapperAI/Hero/HeroCommonAutoAI\x04\x00\x00\x00\x04\x00\x00\x00\x85\x00\x00\x00\x0f\x00\x00\x00deadAgePathj\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.String<\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Hero/536_Ninja/skill/Death\x04\x00\x00\x00\x04\x00\x00\x00PK\x01\x02\x1e\x03\n\x00\x00\x00\x00\x00\x00\x00!\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0c\x00\x00\x00\x00\x00\x00\x00\x00\x00\x10\x00\xedA\x00\x00\x00\x00Prefab_Hero/PK\x01\x02\x1e\x03\n\x00\x00\x00\x00\x00\x00\x00!\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x18\x00\x00\x00\x00\x00\x00\x00\x00\x00\x10\x00\xedA*\x00\x00\x00Prefab_Hero/544_Painter/PK\x01\x02\x1e\x03\n\x00\x00\x00\x00\x00\x00\x00!\x00\xc5z\x03\xef/\x0c\x00\x00/\x0c\x00\x003\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xa4\x81`\x00\x00\x00Prefab_Hero/544_Painter/544_Painter_actorinfo.bytesPK\x05\x06\x00\x00\x00\x00\x03\x00\x03\x00\xe1\x00\x00\x00\xe0\x0c\x00\x00\x00\x00PK\x03\x04\n\x00\x00\x00\x00\x00\x00\x00!\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0c\x00\x00\x00Prefab_Hero/PK\x03\x04\n\x00\x00\x00\x00\x00\x00\x00!\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x1a\x00\x00\x00Prefab_Hero/148_JiangZiYa/PK\x03\x04\n\x00\x00\x00\x00\x00\x00\x00!\x00h-\x11\x99U\x1f\x00\x00U\x1f\x00\x007\x00\x00\x00Prefab_Hero/148_JiangZiYa/148_JiangZiYa_actorinfo.bytesU\x1f\x00\x00\x08\x00\x00\x00ROOTD\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom/\x00\x00\x00\x08\x00\x00\x00TypeAssets.Scripts.GameLogic.CActorInfo\x04\x00\x00\x00\x01\x1f\x00\x00\x0f\x00\x00\x00]\x00\x00\x00\r\x00\x00\x00ActorNameD\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.String\x16\x00\x00\x00\x05\x00\x00\x00V148_JiangZiYa\x04\x00\x00\x00\x04\x00\x00\x00\xf7\x01\x00\x00\x10\x00\x00\x00ArtPrefabLOD0\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTArr\x1b\x00\x00\x00\x08\x00\x00\x00TypeSystem.String[]\x04\x00\x00\x00\xaf\x01\x00\x00\x03\x00\x00\x00\x8d\x00\x00\x00\x0b\x00\x00\x00Elementv\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringH\x00\x00\x00\x05\x00\x00>\n\t\t\t\t<bool name="bUseTargetSkinEffect" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bReplayWhenChangeMesh" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bTrailProtect" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bKeepChildScale" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="applyActionSpeedToParticle" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="extend" value="10" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="particleScaleGrow" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="enableMaxFollowTime" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<float name="maxFollowTime" value="0.000" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bindOnHUD" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<Enum name="showInStatus" value="0" refParamName="" useRefParam="false">\n\t\t\t\t\t<uint name="\xe4\xbb\xbb\xe6\x84\x8f\xe7\x8a\xb6\xe6\x80\x81"/>\n\t\t\t\t\t<uint name="Idle\xe7\x8a\xb6\xe6\x80\x81"/>\n\t\t\t\t\t<uint name="\xe7\xa7\xbb\xe5\x8a\xa8\xe7\x8a\xb6\xe6\x80\x81"\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V2\x04\x00\x00\x00\x04\x00\x00\x001\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xca\x00\x00\x00\x02\x00\x00\x00y\x00\x00\x00\x06\x00\x00\x00v1g\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.String9\x00\x00\x00\x05\x00\x00\x00VPrefab_Skill_Effects/New_Common_Effects/HeroStun\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x008\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xd1\x00\x00\x00\x02\x00\x00\x00\x80\x00\x00\x00\x06\x00\x00\x00v1n\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.String@\x00\x00\x00\x05\x00\x00\x00Vprefab_skill_effects/New_Common_Effects/Dragon_Buff_red\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x004\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xcd\x00\x00\x00\x02\x00\x00\x00|\x00\x00\x00\x06\x00\x00\x00v1j\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.String<\x00\x00\x00\x05\x00\x00\x00Vprefab_skill_effects/New_Common_Effects/Dragon_Buff\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00\xbc\x07\x00\x00\x0e\x00\x00\x00animationsw\x00\t\t<String name="SpecialActionName" value="prefab_characters/prefab_hero/115_gaojianli/skill/a1b2" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bDeadRemove" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bImmeExcute" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bAgeEternal" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="bulletTypeId" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="bulletUpperLimit" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bSpawnBounceBullet" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<Enum name="bulletSkillType" value="0" refParamName="" useRefParam="false">\n\t\t\t\t\t<uint name="\xe9\xbb\x98\xe8\xae\xa4\xe7\xb1\xbb\xe5\x9e\x8b_0"/>\n\t\t\t\t\t<uint name="\xe5\x85\x81\xe8\xae\xb8\xe7\x89\xb9\xe6\xae\x8a\xe6\x89\x93\xe6\x96\xad_1"/>\n\t\t\t\t</Enum>\n\t\t\t\t<bool name="bAbort" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bDestroyedBySpecialBullet" value="false" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="ChangeSkillTrigger\t\t\t\t<bool name="forbidFilterSkill4" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forbidFilterSkill5" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forbidFilterSkill6" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forbidFilterSkill7" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forbidFilterSkill8" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forbidFilterSkill9" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forbidFilterSkill10" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forbidFilterSkill11" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forbidFilterSummonerSkill" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forbidFilterMapSkill" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forbidFilterEquipActiveSkill" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forbidFilterActiveSame="bLayOnNavMesh" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bRealTimeSight" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bOpenSight" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bEnableAnimation" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bBlockObj" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bUseSkin" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bRecordObjPosition" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<TemplateObject name="recordTargeID" objectName="None" id="-1" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bOnlyFollowPos" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<TrackObject name="trackId" id="-1" guid="00000000-0000-0000-0000-000000000000" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="SetCollisionTick0" eventType="SetCollisionTick" guid="dcd824ef-bb03-4fc8-bf5c-a64a29c3c0\t<int name="ExternalRadiusGrowthValue" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="InnerRadius" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="InnerRadiusGrowthValue" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="Rotation" value="160" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="HeightGrow" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="RotationGrow" value="0" refParamName="" useRefParam="false"/>\n\t\t\t</EMSES\x07\x00\x00\x00\x1c\x00\x00\x00\x0e\x00\x00\x00aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00UTF-8\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x009b0dbb76c4f9d3da6c78991155e5e1c2\x00\x00\x00\x00\x8c\x00\x00\x00\x00\x00\x00\x00\x18\x00\x00\x00\x01\x00\x00\x00\x01\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x00\x18\x00\x00\x00\x02\x00\x00\x00\x01\x00\x00\x00\x03\x00\x00\x00\x00\x00\x00\x00\x04\x00\x00\x00\x00\x00\x00\x00\x18\x00\x00\x00\x03\x00\x00\x00\x02\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x00\x18\x00\x00\x00\x04\x00\x00\x00\x02\x00\x00\x00\x03\x00\x00\x00\x00\x00\x00\x00\x04\x00\x00\x00\x00\x00\x00\x00\x18\x00\x00\x00\x05\x00\x00\x00\x02\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x00\x05\x00\x00\x00\x00\x00\x00\x00\x18\x00\x00\x00\x06\x00\x00\x00\x02\x00\x00\x00\x04\x00\x00\x00\x00\x00\x00\x00\x05\x00\x00\x00\x00\x00\x00\x00\x18\x00\x00\x00\x07\x00\x00\x00\x02\x00\x00\x00\x06\x00\x00\x00\x00\x00\x00\x00\x07\x00\x00\x00\x00\x00\x00\x00\x18\x00\x00\x00\x08\x00\x00\x00\x02\x00\x00\x00\x08\x00\x00\x00\x00\x00\x00\x00\t\x00\x00\x00\x00\x00\x00\x00\x18\x00\x00\x00\t\x00\x00\x00\x02\x00\x00\x00\x07\x00\x00\x00\x00\x00\x00\x00\n\x00\x00\x00\x00\x00\x00\x00\x18\x00\x00\x00\n\x00\x00\x00\x02\x00\x00\x00\t\x00\x00\x00\x00\x00\x00\x00\n\x00\x00\x00\x00\x00\x00\x00\x18\x00\x00\x00\x0b\x00\x00\x00\x03\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x00\x18\x00\x00\x00\x0c\x00\x00\x00\x03\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x00\x03\x00\x00\x00\x00\x00\x00\x00\x18\x00\x00\x00\r\x00\x00\x00\x03\x00\x00\x00\x04\x00\x00\x00\x00\x00\x00\x00\x05\x00\x00\x00\x00\x00\x00\x00\x18\x00\x00\x00\x0e\x00\x00\x00\x03\x00\x00\x00\x05\x00\x00\x00\x00\x00\x00\x00\x06\x00\x00\x00\x00\x00\x00\x00\x91\xb0\x00\x00\x08\x00\x00\x00RargetSkillCombine_2" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="TargetSkillLeaveRemove_2" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="TargetSkillCombine_3" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="TargetSkillLeaveRemove_3" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bTriggerBullet" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<String name="BulletActionName" value="prefab_characters/prefab_hero/141_diaochan/skill/extend/exs2b1" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bAgeImmeExcute" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bUseTriggerObj" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bForceUseTriggerObj" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bCheckSight" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bTriggerMode" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bTriggerBounceBullete"/>\n\t\t\t\t<int name="triggerInterval" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="TriggerActorInterval" value="30" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bFilterEnemy" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bFilterFriend" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bFilterHero" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bFileterMonter" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bFilterChest" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bFileterOrgan" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bFilterEye" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bFilterMyself" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bFilterDead" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bFilterHeroPet" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bOnlyOneKillActor" \xe5\x87\x8f\xe5\xb0\x91\xe6\xb3\x95\xe6\x9c\xaf\xe7\xa9\xbf\xe9\x80\x8f"/>\n\t\t\t\t\t<uint name="\xe6\x8a\xa4\xe7\x9b\xbe"/>\n\t\t\t\t\t<uint name="\xe5\xa2\x9e\xe5\x8a\xa0\xe6\x8a\x80\xe8\x83\xbd\xe5\x8d\xb0\xe8\xae\xb0"/>\n\t\t\t\t\t<uint name="\xe8\xa7\xa6\xe5\x8f\x91\xe6\x8a\x80\xe8\x83\xbd\xe5\x8d\xb0\xe8\xae\xb0"/>\n\t\t\t\t\t<uint name="\xe5\x85\x8d\xe7\x96\xab\xe4\xbc\xa4\xe5\xae\xb3"/>\n\t\t\t\t\t<uint name="\xe5\x85\x8d\xe7\x96\xab\xe6\x8e\xa7\xe5\x88\xb6"/>\n\t\t\t\t\t<uint name="\xe8\xbf\x85\xe9\x80\x9f\xe5\xa4\x8d\xe6\xb4\xbb"/>\n\t\t\t\t\t<uint name="\xe6\xb3\x95\xe7\x90\x83\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe9\xa9\xb1\xe6\x95\xa3\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe7\x89\xa9\xe7\x90\x86\xe5\x90\xb8\xe8\xa1\x80"/>\n\t\t\t\t\t<uint name="\xe6\xb3\x95\xe6\x9c\xaf\xe5\x90\xb8\xe8\xa1\x80"/>\n\t\t\t\t\t<uint name="\xe4\xbc\xa4\xe5\xae\xb3\xe5\x85\x8d\xe7\x96\xab\xe7\x8e\x87"/>\n\t\t\t\t\t<uint name="\xe8\x8e\xb7\xe5\x8f\x96\xe8\xa7\x86\xe9\x87\x8e\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe9\x9a\x90\xe8\xba\xab\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe4\xbc\xa4\xe5\xae\xb3\xe8\xbe\x93\xe5\x87\xba\xe7\x8e\x87\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe9\x9f\xa7\xe6\x80\xa7\xe7\x8e\x87\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe5\x86\xb7\xe5\x8d\xb4\xe7\xbc\xa9\xe5\x87\x8f\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe6\x8a\x97\xe6\x9a\xb4\xe7\x8e\x87\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe6\x9d\xa1\xe4\xbb\xb6\xe4\xbc\xa4\xe5\xae\xb3\xe8\xbe\x93\xe5\x87\xba\xe7\x8e\x87\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe5\xbf\xbd\xe7\x95\xa5RVO"/>\n\t\t\t\t\t<uint name="\xe7\x94\x9f\xe5\x91\xbd\xe6\x9d\xa1\xe4\xbb\xb6\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe6\x9b\xb4\xe6\x8d\xa2\xe8\xa1\x80\xe6\x9d\xa1\xe9\xa3\x8e\xe6\xa0\xbc"/>\n\t\t\t\t\t<uint name="\xe7\x9b\xae\xe6\xa0\x87\xe4\xbc\xa4\xe5\xae\xb3\xe5\x8a\xa0\xe6\x88\x90\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe5\x87\xbb\xe6\x9d\x80\xe7\xbb\x8f\xe9\xaa\x8c\xe5\x8a\xa0\xe6\x88\x90\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe5\xa2\x9e\xe5\x8a\xa0\xe7\xbb\x8f\xe9\xaa\x8c\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe5\x8f\x97\xe6\x8e\xa7\xe9\xa2\x9d\xe5\xa4\x96\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe5\x85\x8d\xe7\x96\xab\xe6\x9a\xb4\xe5\x87\xbb\xe6\x95\x88\xe6\x9e\x9c"/>\n\t\t\t\t\t<uint name="\xe9\x99\x90\xe5\x88\xb6\xe6\x9c\x80\xe5\xa4\xa7\xe4\xbc\xa4\xe5\xae\xb3\xe6\x95\x88\xe6\x9e\x9c"<int name="level3Id" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="level4Id" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="level5Id" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="level6Id" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bOtherSkillAbort" value="false" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="SkillUseCacheTick0" eventType="SkillUseCacheTick" guid="53c33571-7838-484f-9f06-7b93d4bc28e0" enabled="true" useRefParam="false" refParamName="" r="0.000" g="1.000" b="0.217" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Event eventName="SkillUseCacheTick" time="0.350" isDuration="false">\n\t\t\t\t<TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="SpawnObjectDuration0" eventType="SpawnObjectDuration" guid="e8a22af8-4078-4313-893b-f729c0f328ed" enabled="false" useRalse"/>\n\t\t\t\t<bool name="bUseRealScaling" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bEnableOptCull" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bBulletPos" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bUseHeroLocalForward" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<TemplateObject name="lookTargetId" objectName="None" id="-1" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bBulletDir" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="applyActionSpeedToAnimation" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bBullerPosDir" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bOnlyFollowPos" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bRotateFollowCamera" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bRandomRotation" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<EulerAngle name="randRotBegin" x="0.ramName="" useRefParam="false"/>\n\t\t\t\t<int name="changeSkillID4Probability" value="100" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="recoverSkillID" value="612800" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bCheckCondition" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bOvertimeCD" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bSendEvent" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bAbort" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<TemplateObject name="attackTargetId" objectName="None" id="-1" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<Enum name="refSkillSlot" value="1" refParamName="" useRefParam="false">\n\t\t\t\t\t<uint name="\xe6\x99\xae\xe6\x94\xbb"/>\n\t\t\t\t\t<uint name="\xe6\x8a\x80\xe8\x83\xbd1"/>\n\t\t\t\t\t<uint name="\xe6\x8a\x80\xe8\x83\xbd2"/>\n\t\t\t\t\t<uint name="\xe6\x8a\x80\xe8\x83\xbd3"/>\n\t\t\t\t\t<uint name="\xe6\x8a\x80\xe8\x83\xbd4"/>\n\t\t\t\t\t<uint name="\xe5\xa4\xa9\xe8\xb5\x8b\xe6\x8a\x80\xe8\x83\xbd"/>\n\t\t\t\t\t<uint name="\xe5\x9b\x9e\xe5\x9f\x8e"/>\n\t\t\t\t\t<uint name="\xe9\xa5\xb0\xe5\x93\x81\xe6\xa0\x8f\xe6\x8a\x80\xe8\x83\xbd"/>\n\t\t\t\t\t<uint name=""/>\n\t\t\t\t</Enum>\n\t\t\t\t<int name="level0Id" valuname="\xe9\x98\xbb\xe6\x8c\xa1\xe6\x89\x80\xe6\x9c\x89\xe9\x98\xb5\xe8\x90\xa5"/>\n\t\t\t\t</Enum>\n\t\t\t\t<bool name="bVaildBlockForSelfTeamHero" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bVaildBlockForEnemyTeamHero" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<Vector3i name="Pos" x="0" y="0" z="-1000" refParamName="" useRefParam="false"/>\n\t\t\t\t<Vector3i name="Size" x="2000" y="10000" z="3000" refParamName="" useRefParam="false"/>\n\t\t\t\t<Array name="PosList" refParamName="" useRefParam="false" type="Vector3i"/>\n\t\t\t\t<int name="Radius" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="SectorRadius" value="1000" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="Height" value="500" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="SectorExternalRadiusGrowthValue" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="SectorInnerRadius" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="SectorInnerRadiusGrowthValue" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="Degree" value="160" refP\x00\x00\x00\x02\x00\x00\x00\x7f\x00\x00\x00\x06\x00\x00\x00v1m\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.String?\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Hero/commonresource/Dead_Born\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x003\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xcc\x00\x00\x00\x02\x00\x00\x00{\x00\x00\x00\x06\x00\x00\x00v1i\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.String;\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Hero/538_Iggy/skill/Death\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x000\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xc9\x00\x00\x00\x02\x00\x00\x00x\x00\x00\x00\x06\x00\x00\x00v1f\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.String8\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Hero/538_Iggy/skill/A1\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x002\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xcb\x00\x00\x00\x02\x00\x00\x00z\x00\x00\x00\x06\x00\x00\x00v1h\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.String:\x00\x00\x00\x05\x00\x00\x00Vprefab_characters/prefab_hero/\x00h\x00\x00\x00\x01\x00\x00\x00`\x00\x00\x00\x0b\x00\x00\x00ElementI\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom4\x00\x00\x00\x08\x00\x00\x00TypeAssets.Scripts.GameLogic.TransformConfig\x04\x00\x00\x00\x04\x00\x00\x00k\x00\x00\x00\x14\x00\x00\x00SpecialFadeTimesK\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTArr6\x00\x00\x00\x08\x00\x00\x00TypeAssets.Scripts.GameLogic.SpeicalFadeTime[]\x04\x00\x00\x00\x04\x00\x00\x00S\x00\x00\x00\r\x00\x00\x00hudHeight:\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\r\x00\x00\x00\x05\x00\x00\x00V2200\x04\x00\x00\x00\x04\x00\x00\x00g\x00\x00\x00\x0b\x00\x00\x00HudTypeP\x00\x00\x00\x03\x00\x00\x00\x0e\x00\x00\x00\x06\x00\x00\x00JTEnum0\x00\x00\x00\x08\x00\x00\x00TypeAssets.Scripts.GameLogic.HudCompType\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00n\x00\x00\x00\x11\x00\x00\x00collisionTypeQ\x00\x00\x00\x03\x00\x00\x00\x0e\x00\x00\x00\x06\x00\x00\x00JTEnum1\x00\x00\x00\x08\x00\x00\x00TypeNucleusDrive.Share.CollisionShapeType\n\x00\x00\x00\x05\x00\x00\x00V2\x04\x00\x00\x00\x04\x00\x00\x00$\x01\x00\x00\x14\x00\x00\x00iCollisionCenter&\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom\x11\x00\x00\x00\x08\x00\x00\x00TypeVInt3\x04\x00\x00\x00\xe2\x00\x00\x00\x03\x00\x00\x00H\x00\x00\x00\x05\x00\x00\x00x7\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V0\x04\x00\x00\x00\x04\x00\x00\x00J\x00\x00\x00\x05\x00\x00\x00y9\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\x0c\x00\x00\x00\x05\x00\x00\x00V200\x04\x00\x00\x00\x04\x00\x00\x00H\x00\x00\x00\x05\x00\x00\x00z7\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V0\x04\x00\x00\x00\x04\x00\x00\x00W\x00\x00\x00\x11\x00\x00\x00iBulletHeight:\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\r\x00\x00\x00\x05\x00\x00\x00V1600\x04\x00\x00\x00\x04\x00\x00\x00v\x00\x00\x00\x12\x00\x00\x00BtResourcePathX\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.String*\x00\x00\x00\x05\x00\x00\x00VWrapperAI/Soldier/BTSoldierNormal\x04\x00\x00\x00\x04\x00\x00\x00\x8d\x00\x00\x00\x0f\x00\x00\x00deadAgePathramName="" useRefParam="false"/>\n\t\t\t\t<bool name="bFilterSpecialType2" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bOnlyBeControledActor" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bOnlyPet" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bOnlyAttackerPet" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bOnlyDeadOrgan" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bFilterCanntAttackOrgan" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="TriggerActorCount" value="32" refParamName="" useRefParam="false"/>\n\t\t\t\t<Enum name="SelectMode" value="0" refParamName="" useRefParam="false">\n\t\t\t\t\t<uint name="\xe9\x9a\x8f\xe6\x9c\xba\xe9\x80\x89\xe6\x8b\xa9"/>\n\t\t\t\t\t<uint name="\xe8\xa1\x80\xe9\x87\x8f\xe9\x80\x89\xe6\x8b\xa9"/>\n\t\t\t\t\t<uint name="\xe6\x8c\x89\xe7\x9c\xbc\xe7\x9a\x84\xe8\xa7\x84\xe5\x88\x99\xe9\x80\x89\xe6\x8b\xa9"/>\n\t\t\t\t</Enum>\n\t\t\t\t<int name="CollideMaxCount" value="1" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="MaxTriggerCount" value="-1" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="MaxSelfBuffCount" am="false" />\r\n        <bool name="bExtraBuff" value="false" refParamName="" useRefParam="false" />\r\n        <bool name="bOverrideParam" value="false" refParamName="" useRefParam="false" />\r\n        <int name="buffOverrideParam1" value="0" refParamName="" useRefParam="false" />\r\n        <int name="buffOverrideParam2" value="0" refParamName="" useRefParam="false" />\r\n        <int name="buffOverrideParam3" value="0" refParamName="" useRefParam="false" />\r\n        <int name="buffOverrideParam4" value="0" refParamName="" useRefParam="false" />\r\n        <int name="buffOverrideParam5" value="0" refParamName="" useRefParam="false" />\r\n        <TemplateObject name="paramTargetId" objectName="None" id="-1" isTemp="false" refParamName="" useRefParam="false" />\r\n        <TemplateObject name="paramTargetId2" objectName="None" id="-1" isTemp="false" refParamName="" useRefParam="false" />\r\n      </Event>\r\n    </Track>\r\n    <Track trackName="StopTrack1" eventType="StopTrack" guid="4ce273d3-51d6-4fe0-8fbe-1ff46fefa576" enabl guid="884649fb-eee1-4f09-8e8c-136817834eb9" enabled="true" useRefParam="false" refParamName="" r="0.900" g="0.000" b="1.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Event eventName="SetBehaviourModeTick" time="0.000" isDuration="false">\n\t\t\t\t<TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="stopMove" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="clearMove" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="stopCurSkill" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="delayStopCurSkill" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="deadControl" value="false" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="SetAttackDirDuration0" eventType="SetAttackDirDuration" guid="13f98c0c-0c95-4e18-aeb2-1fef43e76e8b" enabled="true" useRefParam="false" refParamName="" r="1.000" g="0.333" b="0="SkillInputCacheDuration" time="0.233" length="0.100" isDuration="true">\n\t\t\t\t<TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="cacheSkill" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forceCacheSkill" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bCacheSkillReCalcLock" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="cacheMove" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forceCacheMove" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="checkMoveAbortCurSkill" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="checkNoMove" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="clearCacheMoveWhenEntering" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="clearCacheMoveWhenLeaving" value="false" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="PlayAnimDure"/>\n\t\t\t\t<int name="animatorOverrideLayer" value="-1" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bLoop" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<float name="crossFadeTime" value="0.100" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bUseFadeOutTime" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<float name="fadeOutTime" value="0.200" refParamName="" useRefParam="false"/>\n\t\t\t\t<float name="startTime" value="0.000" refParamName="" useRefParam="false"/>\n\t\t\t\t<float name="endTime" value="99999.000" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="applyActionSpeed" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="alwaysAnimate" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bKeepOldSpeed" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bCanNotBeCulled" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<String name="beginClipName" value="" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bPlayBeginCliTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringK\x00\x00\x00\x05\x00\x00\x00Vprefab_skill_effects/tongyong_effects/tongyong_hurt/fireta_hurt_01\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00MSES\x07\x00\x00\x00 \x00\x00\x00\x04\x00\x00\x00aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00UTF-8\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00825732d46fb1b030cdac35cc22c3f23d\x00\x00\x00\x00\x8c\x00\x00\x00\x00\x00\x00\x00\x1c\x00\x00\x00\x07\x00\x00\x00\x14\x00\x00\x00A409CCAC72376898_##\x00\x1c\x00\x00\x00\x1e\x00\x00\x00\x14\x00\x00\x000629BC043F5D2625_##\x00\x1c\x00\x00\x00d\x00\x00\x00\x14\x00\x00\x007D56267D87A29EDD_##\x00\x1c\x00\x00\x00m\x01\x00\x00\x14\x00\x00\x00DFB6F47F471FD135_##\x00\x13\x0f\x00\x00\x08\x00\x00\x00ROOTC\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom.\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.AssetReferenceSet\x04\x00\x00\x00\xc0\x0e\x00\x00\x01\x00\x00\x00\xb8\x0e\x00\x00\x0e\x00\x00\x00baseSubsetF\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom1\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.AssetReferenceSubset\x04\x00\x00\x00\\\x0e\x00\x00\x04\x00\x00\x00l\x05\x00\x00\x0b\x00\x00\x00actionsw\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCusb\x00\x00\x00\x08\x00\x00\x00TypeSystem.Collections.Generic.List`1[AssetRefAnalyser.Pair`2[System.String,System.Int32]]\x04\x00\x00\x00\xe2\x04\x00\x00\x04\x00\x00\x005\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xce\x00\x00\x00\x02\x00\x00\x00}\x00\x00\x00\x06\x00\x00\x00v1k\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.String=\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Soldier/Soldier1/skill/M1A1\x04\x00\x00\x00\x04\x00>\n\t\t\t\t<bool name="bTargetPosition" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<Vector3i name="targetPosition" x="0" y="0" z="0" refParamName="" useRefParam="true"/>\n\t\t\t\t<String name="prefabName" value="prefab_characters/commonempty" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bMoveCollision" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="recreateExisting" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="superTranslation" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="modifyTranslation" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<Vector3i name="translation" x="-600" y="1400" z="500" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="modifyDirection" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<Enum name="modifyDirUsage" value="0" refParamName="" useRefParam="false">\n\t\t\t\t\t<uint name="\xe5\xbd\x93[\xe5\x8f\x82\xe8\x80\x83\xe5\xaf\xb9\xe8\xb1\xa1]\xe6\x9c\x89\xe5\x80\xbc\xe6\x97\xb6\xe4\xb8\x8d\xe4\xbd\xbf\xe7\x94\xa8"/>\n\t\t\t\t\t<uint name="\xe4\xbd\x9c\xe4\xb8\xba\xe6\x9c\xac\xe7\x89\xa9\xe4\xbd\x93\xe6\x9c\x9d\xe5\x90\x91"/>\n\t\t\t\t\t<uint name="\xe6\x9c\xac\xe7\x89\xa9\xe4\xbd\x93\xe6\x9c\x9d\xe5\x90\x91\xe5\xae\x83"/>\n\t\t="" useRefParam="false"/>\n\t\t\t\t<int name="layer" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="enableTag" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<String name="tag" value="" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="applyActionSpeedToAnimation" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="applyActionSpeedToParticle" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="sightRadius" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bSameVisibleAsAttacker" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bUseSkinAdvance" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<TemplateObject name="visionActorId" objectName="\xe6\x94\xbb\xe5\x87\xbb\xe8\x80\x85" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bVisibleByFow" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bInvisibleBullet" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bForbidBulletInObstacle" va\t\t<uint name="\xe6\xb3\x95\xe6\x9c\xaf\xe4\xbc\xa4\xe5\xae\xb3"/>\n\t\t\t\t\t<uint name="\xe7\x9c\x9f\xe5\xae\x9e\xe4\xbc\xa4\xe5\xae\xb3"/>\n\t\t\t\t\t<uint name="\xe5\x9b\x9e\xe5\xa4\x8d\xe7\x94\x9f\xe5\x91\xbd\xe5\x80\xbc"/>\n\t\t\t\t\t<uint name="\xe5\xa2\x9e\xe5\x8a\xa0\xe6\x94\xbb\xe5\x87\xbb\xe9\x80\x9f\xe5\xba\xa6"/>\n\t\t\t\t\t<uint name="\xe5\x87\x8f\xe5\xb0\x91\xe6\x94\xbb\xe5\x87\xbb\xe9\x80\x9f\xe5\xba\xa6"/>\n\t\t\t\t\t<uint name="\xe5\xa2\x9e\xe5\x8a\xa0\xe7\xa7\xbb\xe5\x8a\xa8\xe9\x80\x9f\xe5\xba\xa6"/>\n\t\t\t\t\t<uint name="\xe5\x87\x8f\xe5\xb0\x91\xe7\xa7\xbb\xe5\x8a\xa8\xe9\x80\x9f\xe5\xba\xa6"/>\n\t\t\t\t\t<uint name="\xe6\x8f\x90\xe9\xab\x98\xe6\x94\xbb\xe5\x87\xbb\xe5\x8a\x9b"/>\n\t\t\t\t\t<uint name="\xe9\x99\x8d\xe4\xbd\x8e\xe6\x94\xbb\xe5\x87\xbb\xe5\x8a\x9b"/>\n\t\t\t\t\t<uint name="\xe5\x90\xb8\xe8\xa1\x80"/>\n\t\t\t\t</Enum>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="TriggerParticleTick0" eventType="TriggerParticleTick" guid="c41c436a-6fd5-4207-a69b-f3ffebeadf55" enabled="true" useRefParam="false" refParamName="" r="1.000" g="0.583" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Event eventName="TriggerParticleTick" time="0.000" isDuration="false">\n\t\t\t\t<TemplateObject name="targetId" objectName="target" id="1" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<TemplateObject name="objectSpaceId" objectName="target" id="1" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bDonotAttackToMesh" valuSoundTick7" eventType="PlayHeroSoundTick" guid="a23129b2-cb41-44f8-93ff-cf6c2ceaf519" enabled="true" refParamName="" useRefParam="false" r="0.000" g="1.000" b="1.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Event eventName="PlayHeroSoundTick" time="0.000" isDuration="false">\n\t\t\t\t<TemplateObject name="targetId" objectName="target" id="1" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<TemplateObject name="sourceId" objectName="None" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<String name="eventName" value="Play_Meilin_Wanou_Skill_Hit_1" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="use1P3PSwitch" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="useSkinSwitch" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<Array name="extraSkinId" refParamName="" useRefParam="false" type="uint"/>\n\t\t\t</Event>\n\t\t</Track>\n\t</Action>\n</Project>\n\nPK\x03\x04\n\x00\x00\x00\x00\x00\x00\x00!\x00\xffZ\x87\xc0\xeaa\x00\x00\xeaa\x00\x00*\x00\x00\x00Prefab_Monster/137_SiMaYi_Pet/skill/A2.xml<?xLLY\x04\x00\x00\x00\x04\x00\x00\x00,\x00\x00\x00\x0b\x00\x00\x00Element\x15\x00\x00\x00\x01\x00\x00\x00\r\x00\x00\x00\x08\x00\x00\x00NULLY\x04\x00\x00\x00\x04\x00\x00\x00V\x00\x00\x00\x1a\x00\x00\x00PreloadAnimatorEffects0\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTArr\x1b\x00\x00\x00\x08\x00\x00\x00TypeSystem.String[]\x04\x00\x00\x00\x04\x00\x00\x00A\x06\x00\x00\x0b\x00\x00\x00ElementE\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom0\x00\x00\x00\x08\x00\x00\x00TypeAssets.Scripts.GameLogic.SkinElement\x04\x00\x00\x00\xe9\x05\x00\x00\x05\x00\x00\x00\x01\x02\x00\x00\x14\x00\x00\x00ArtSkinPrefabLOD0\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTArr\x1b\x00\x00\x00\x08\x00\x00\x00TypeSystem.String[]\x04\x00\x00\x00\xb5\x01\x00\x00\x03\x00\x00\x00\x8f\x00\x00\x00\x0b\x00\x00\x00Elementx\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringJ\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Hero/506_DarkKnight/5067_DarkKnight_LOD1\x04\x00\x00\x00\x04\x00\x00\x00\x8f\x00\x00\x00\x0b\x00\x00\x00Elementx\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringJ\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Hero/506_DarkKnight/5067_DarkKnight_LOD2\x04\x00\x00\x00\x04\x00\x00\x00\x8f\x00\x00\x00\x0b\x00\x00\x00Elementx\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringJ\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Hero/506_DarkKnight/5067_DarkKnight_LOD3\x04\x00\x00\x00\x04\x00\x00\x00\xa4\x00\x00\x00\x16\x00\x00\x00ArtSkinPrefabLODEx0\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTArr\x1b\x00\x00\x00\x08\x00\x00\x00TypeSystem.String[]\x04\x00\x00\x00V\x00\x00\x00\x01\x00\x00\x00N\x00\x00\x00\x0b\x00\x00\x00Element7\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.String\t\x00\x00\x00\x05\x00\x00\x00V\x04\x00\x00\x00\x04\x00\x00\x00\x07\x02\x00\x00\x17\x00\x00\x00ArtSkinLobbyShowLOD0\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTArr\x1b\x00\x00\x00\x08\x00\x00\x00TypeSystem.String[]\x04\x00\x00\x00\xb8\x01\x00\x00\x03\x00\x00\x00\x90\x00\x00\x00\x0b\x00\x00\x00Elementy\x00\x00\x00\x03\x00\x00\x00\t\t<bool name="abortFilterSkill9" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="abortFilterMove" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="abortFilterDamage" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forbidMoveRotate" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="delaySkillAbort" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<Enum name="protectAbortLevel" value="0" refParamName="" useRefParam="false">\n\t\t\t\t\t<uint name="\xe4\xb8\x8d\xe4\xbf\x9d\xe6\x8a\xa4"/>\n\t\t\t\t\t<uint name="\xe4\xbf\x9d\xe6\x8a\xa4\xe5\xbb\xb6\xe8\xbf\x9f\xe6\x89\x93\xe6\x96\xad"/>\n\t\t\t\t\t<uint name="\xe4\xbf\x9d\xe6\x8a\xa4\xe5\xbc\xba\xe5\x88\xb6\xe6\x89\x93\xe6\x96\xad"/>\n\t\t\t\t</Enum>\n\t\t\t\t<bool name="ImmuneNegative" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="ImmuneControl" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forbidEnergyRecover" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="MoveIgnoreObstructArea" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forbidCollisionDetection" valu\n        <int name="SelfSkillCombineID_3" value="0" refParamName="" useRefParam="false" />\r\n        <int name="TargetSkillCombine_1" value="523000" refParamName="" useRefParam="false" />\r\n        <int name="TargetSkillCombine_2" value="0" refParamName="" useRefParam="false" />\r\n        <int name="TargetSkillCombineID1Probability" value="0" refParamName="" useRefParam="false" />\r\n        <int name="TargetSkillCombineID2Probability" value="0" refParamName="" useRefParam="false" />\r\n        <int name="TargetSkillCombineID3Probability" value="0" refParamName="" useRefParam="false" />\r\n        <bool name="bCheckSight" value="false" refParamName="" useRefParam="false" />\r\n        <bool name="bCheckSkillLevel" value="false" refParamName="" useRefParam="false" />\r\n        <Enum name="refSkillSlot" value="1" refParamName="" useRefParam="false">\r\n          <uint name="\xe6\x99\xae\xe6\x94\xbb" />\r\n          <uint name="\xe6\x8a\x80\xe8\x83\xbd1" />\r\n          <uint name="\xe6\x8a\x80\xe8\x83\xbd2" />\r\n          <uint name="\xe6\x8a\x80\xe8\x83\xbd3" />\r\n          <uint name="\xe6\x8a\x80\xe8\x83\xbd4" />\r\n \x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00\x0f\x03\x00\x00\x19\x00\x00\x00particlesInOtherLayerw\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCusb\x00\x00\x00\x08\x00\x00\x00TypeSystem.Collections.Generic.List`1[AssetRefAnalyser.Pair`2[System.String,System.Int32]]\x04\x00\x00\x00w\x02\x00\x00\x02\x00\x00\x009\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xd2\x00\x00\x00\x02\x00\x00\x00\x81\x00\x00\x00\x06\x00\x00\x00v1o\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.StringA\x00\x00\x00\x05\x00\x00\x00VPrefab_Skill_Effects/New_Common_Effects/BlueTower_Bullet\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x006\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\xcf\x00\x00\x00\x02\x00\x00\x00~\x00\x00\x00\x06\x00\x00\x00v1l\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.String>\x00\x00\x00\x05\x00\x00\x00VPrefab_Skill_Effects/New_Common_Effects/BlueTower_Hit\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00MSES\x07\x00\x00\x00\xbe\x00\x00\x00:\x00\x00\x00aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00UTF-8\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00189d89e27401dc8d9af987c9418892f7\x00\x00\x00\x00\x8c\x00\x00\x00\x00\x00\x00\x00\xab\x00\x00\x00\x02\x00\x00\x00\x00\n\x00\x00\x005v5\xe5\x8c\xb9\xe9\x85\x8d\x00\x02\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00Param="false"/>\n\t\t\t\t<int name="particleScaleGrow" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<Enum name="ReplacementUsage" value="0" refParamName="" useRefParam="false">\n\t\t\t\t\t<uint name="\xe6\x97\xa0"/>\n\t\t\t\t\t<uint name="\xe5\x9b\x9e\xe5\x9f\x8e\xe7\x89\xb9\xe6\x95\x88"/>\n\t\t\t\t\t<uint name="\xe5\x87\xbb\xe6\x9d\x80\xe7\x89\xb9\xe6\x95\x88"/>\n\t\t\t\t\t<uint name="\xe6\xb3\x89\xe6\xb0\xb4\xe5\x8a\xa0\xe9\x80\x9f\xe7\x89\xb9\xe6\x95\x88"/>\n\t\t\t\t</Enum>\n\t\t\t\t<Enum name="ReplacementSubUsage" value="0" refParamName="" useRefParam="false">\n\t\t\t\t\t<uint name="\xe6\x97\xa0"/>\n\t\t\t\t\t<uint name="\xe5\x9b\x9e\xe5\x9f\x8e\xe8\x90\xbd\xe5\x9c\xb0\xe7\x89\xb9\xe6\x95\x88"/>\n\t\t\t\t</Enum>\n\t\t\t\t<bool name="bNoDynamicLod" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bMeshResouce" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bAllowEmptyEffect" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="applyActionSpeedToParticle" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="extend" value="10" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bOnlyFollowPos" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bRotateFollowCamera" value" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Condition id="0" guid="efdb163c-b41c-4d39-b682-49e0e463281a" status="true"/>\n\t\t\t<Event eventName="ForbidAbilityDuration" time="0.000" length="0.500" isDuration="true">\n\t\t\t\t<TemplateObject name="attackerId" objectName="target" id="1" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forbidMove" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forbidSkill" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forceForbidding" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forbidSkillAndHideBtn" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forbidFilterSkill0" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forbidFilterSkill1" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forbidFilterSkill2" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="forbidFilterSkill3" valame="\xe5\xa4\xa9\xe8\xb5\x8b\xe6\x8a\x80\xe8\x83\xbd"/>\n\t\t\t\t\t<uint name="\xe5\x9b\x9e\xe5\x9f\x8e"/>\n\t\t\t\t\t<uint name="\xe9\xa5\xb0\xe5\x93\x81\xe6\xa0\x8f\xe6\x8a\x80\xe8\x83\xbd"/>\n\t\t\t\t\t<uint name=""/>\n\t\t\t\t</Enum>\n\t\t\t\t<int name="refSkillLevel" value="0" refParamName="" useRefParam="false"/>\n\t\t\t\t<Enum name="compareOPType" value="3" refParamName="" useRefParam="false">\n\t\t\t\t\t<uint name="\xe4\xb8\x8d\xe6\xaf\x94\xe8\xbe\x83"/>\n\t\t\t\t\t<uint name="\xe5\xb0\x8f\xe4\xba\x8e"/>\n\t\t\t\t\t<uint name="\xe5\xb0\x8f\xe7\xad\x89\xe4\xba\x8e"/>\n\t\t\t\t\t<uint name="\xe7\xad\x89\xe4\xba\x8e"/>\n\t\t\t\t\t<uint name="\xe5\xa4\xa7\xe4\xba\x8e"/>\n\t\t\t\t\t<uint name="\xe5\xa4\xa7\xe7\xad\x89\xe4\xba\x8e"/>\n\t\t\t\t\t<uint name=""/>\n\t\t\t\t</Enum>\n\t\t\t\t<bool name="bFilterMajorMonster" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bFilterMinorMonster" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bFilterSoldier" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bFilterOtherMonster" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bAddEffectCount" value="true" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="HitTriggerDuration0" eventType="HitTriggerDuration" guid="f1307d98-07[System.String,System.Int32]\x04\x00\x00\x00\xf2\x00\x00\x00\x02\x00\x00\x00\xa1\x00\x00\x00\x06\x00\x00\x00v1\x8f\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.Stringa\x00\x00\x00\x05\x00\x00\x00VPrefab_Characters/Prefab_Organ/Tower/New_RedTower_High/skill/New_RedTower_High_A1E1_Slow\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00\x99\x01\x00\x00\x0c\x00\x00\x00skillIDsw\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCusb\x00\x00\x00\x08\x00\x00\x00TypeSystem.Collections.Generic.List`1[AssetRefAnalyser.Pair`2[System.UInt32,System.Int32]]\x04\x00\x00\x00\x0e\x01\x00\x00\x01\x00\x00\x00\x06\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.UInt32,System.Int32]\x04\x00\x00\x00\x9f\x00\x00\x00\x02\x00\x00\x00N\x00\x00\x00\x06\x00\x00\x00v1<\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.UInt32\x0e\x00\x00\x00\x05\x00\x00\x00V75013\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00\xb4\x04\x00\x00\x11\x00\x00\x00skillCombinesw\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCusb\x00\x00\x00\x08\x00\x00\x00TypeSystem.Collections.Generic.List`1[AssetRefAnalyser.Pair`2[System.UInt32,System.Int32]]\x04\x00\x00\x00$\x04\x00\x00\x04\x00\x00\x00\x07\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.UInt32,System.Int32]\x04\x00\x00\x00\xa0\x00\x00\x00\x02\x00\x00\x00O\x00\x00\x00\x06\x00\x00\x00v1=\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.UInt32\x0f\x00\x00\x00\x05\x00\x00\x00V750130\x04\x00\x00\x00\x04\x00\x00<TemplateObject name="VirtualAttachBulletId" objectName="None" id="-1" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bUseAttachBulletShape" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<String name="resourceName" value="prefab_skill_effects/hero_skill_effects/502_astrid/astrid_natk01_hurt01" refParamName="" useRefParam="false"/>\n\t\t\t\t<String name="resourceName2" value="" refParamName="" useRefParam="false"/>\n\t\t\t\t<String name="resourceName3" value="" refParamName="" useRefParam="false"/>\n\t\t\t\t<float name="lifeTime" value="1.000" refParamName="" useRefParam="false"/>\n\t\t\t\t<String name="bindPointName" value="" refParamName="" useRefParam="false"/>\n\t\t\t\t<Vector3 name="bindPosOffset" x="0.000" y="1.000" z="0.000" refParamName="" useRefParam="false"/>\n\t\t\t\t<EulerAngle name="bindRotOffset" x="0.000" y="0.000" z="0.000" refParamName="" useRefParam="false"/>\n\t\t\t\t<Vector3 name="scaling" x="1.000" y="1.000" z="1.000" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bEnableOptCull" value\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00\x05\x01\x00\x00\x0b\x00\x00\x00ElementT\x00\x00\x00\x02\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTCom?\x00\x00\x00\x08\x00\x00\x00TypeAssetRefAnalyser.Pair`2[System.String,System.Int32]\x04\x00\x00\x00\x9e\x00\x00\x00\x02\x00\x00\x00M\x00\x00\x00\x06\x00\x00\x00v1;\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x19\x00\x00\x00\x08\x00\x00\x00TypeSystem.String\r\x00\x00\x00\x05\x00\x00\x00VAtk2\x04\x00\x00\x00\x04\x00\x00\x00I\x00\x00\x00\x06\x00\x00\x00v27\x00\x00\x00\x03\x00\x00\x00\r\x00\x00\x00\x06\x00\x00\x00JTPri\x18\x00\x00\x00\x08\x00\x00\x00TypeSystem.Int32\n\x00\x00\x00\x05\x00\x00\x00V1\x04\x00\x00\x00\x04\x00\x00\x00PK\x03\x04\n\x00\x00\x00\x00\x00\x00\x00!\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0e\x00\x00\x00508_Zhadanren/PK\x03\x04\n\x00\x00\x00\x00\x00\x00\x00!\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x14\x00\x00\x00508_Zhadanren/skill/PK\x03\x04\n\x00\x00\x00\x00\x00\x00\x00!\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x1b\x00\x00\x00508_Zhadanren/skill/extend/PK\x03\x04\n\x00\x00\x00\x00\x00\x00\x00!\x00\x11\xe7\x15!\x06x\x00\x00\x06x\x00\x00#\x00\x00\x00508_Zhadanren/skill/extend/exA4.xml<?xml version="1.0" encoding="utf-8"?>\n<Project>\n\t<TemplateObjectList>\n\t\t<TemplateObject objectName="self" id="0" isTemp="false"/>\n\t\t<TemplateObject objectName="target" id="1" isTemp="false"/>\n\t\t<TemplateObject objectName="bullet" id="2" isTemp="true"/>\n\t</TemplateObjectList>\n\t<RefParamList>\n\t\t<Vector3i name="targetdir" x="0" y="0" z="0" refParamName="" useRefParam="false"/>\n\t\t<Vector3i name="_BulletDir" x="0" y="0" z="0" refParamName="" useRefParam="false"/>\n\t</RefParamList>\n\t<Action tag="" length="1.000" loop="false">\n\t\t<Tram="false"/>\n\t\t\t\t<bool name="bImmediateRotate" value="true" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="SkillCDTriggerTick0" eventType="SkillCDTriggerTick" guid="ed9f0f3d-9931-4fb8-a5fa-b455c6cbe800" enabled="true" useRefParam="false" refParamName="" r="1.000" g="0.000" b="0.700" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Event eventName="SkillCDTriggerTick" time="0.000" isDuration="false">\n\t\t\t\t<TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="useSlotType" value="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<Enum name="slotType" value="0" refParamName="" useRefParam="false">\n\t\t\t\t\t<uint name="\xe6\x99\xae\xe9\x80\x9a"/>\n\t\t\t\t\t<uint name="\xe6\x8a\x80\xe8\x83\xbd1"/>\n\t\t\t\t\t<uint name="\xe6\x8a\x80\xe8\x83\xbd2"/>\n\t\t\t\t\t<uint name="\xe6\x8a\x80'
ZSTD_DICT = zstd_dict()

def get_compressor():
    if ZSTD_DICT:
        zd = zstd.ZstdCompressionDict(ZSTD_DICT)
        return zstd.ZstdCompressor(dict_data=zd)
    return zstd.ZstdCompressor()

def get_decompressor():
    if ZSTD_DICT:
        zd = zstd.ZstdCompressionDict(ZSTD_DICT)
        return zstd.ZstdDecompressor(dict_data=zd)
    return zstd.ZstdDecompressor()

def process_bytes(data):
    zstd_magic = b'(\xb5/\xfd'
    try:
        if zstd_magic in data:
            data = data[data.find(zstd_magic):]
            return get_decompressor().decompress(data)
        else:
            compressed = get_compressor().compress(data)
            out = bytearray(compressed)
            out[0:0] = len(data).to_bytes(4, 'little')
            out[0:0] = b'"J\x00\xef'
            return bytes(out)
    except: return data
K_ZMAGIC = b'(\xb5/\xfd'
K_ZHEAD = b'"J\x00\xef'

def k_decompress(data):
    if zstd is None: return None
    pos = data.find(K_ZMAGIC, 0, 32)
    if pos < 0: return None
    frame = data[pos:]
    try: return get_decompressor().decompress(frame)
    except Exception: pass
    try: return get_decompressor().stream_reader(BytesIO(frame)).read()
    except Exception: return None
K_AGES_LEVEL = 22
K_BOM = b'\xef\xbb\xbf'
_Z_ORIG = {}

def k_compress(data, level=None):
    if zstd is None: raise RuntimeError('ไม่มี zstandard — pip install zstandard')
    if level is None: comp = get_compressor()
    elif ZSTD_DICT: comp = zstd.ZstdCompressor(level=level, dict_data=zstd.ZstdCompressionDict(ZSTD_DICT))
    else: comp = zstd.ZstdCompressor(level=level)
    return K_ZHEAD + len(data).to_bytes(4, 'little') + comp.compress(data)
def k_compress_ages(data): return k_compress(data, K_AGES_LEVEL if len(data) <= 1048576 else 19)

class BinaryParser:
    def __init__(self, file_handle):
        self.file_handle = file_handle
        self.root = None
    def read_int(self):
        bytes_data = self.file_handle.read(4)
        if not bytes_data or len(bytes_data) < 4: return 0
        return int.from_bytes(bytes_data, 'little')
    def read_string(self):
        length = self.read_int()
        if length <= 4: return ''
        return self.file_handle.read(length - 4).decode('utf-8', errors='ignore')
    def read_attribute(self):
        current_position = self.file_handle.tell()
        offset = self.read_int()
        attr_type = self.read_int()
        if offset <= 8: return {}
        data = self.file_handle.read(offset - 8).decode('utf-8', errors='ignore')
        self.file_handle.seek(current_position + offset, 0)
        if attr_type == 5: return data[1:]
        if attr_type == 6:
            if not data.startswith('JT'): return {'Var_Raw': data}
            return {'Var': {'JTArr': 'Array', 'JTPri': 'String'}.get(data, data[2:])}
        if attr_type == 8:
            if not data.startswith('Type'): return {'Type_Raw': data}
            return {'Type': data[4:]}
        return {str(attr_type): data}
    def parse_node(self):
        node_size = self.read_int()
        start_position = self.file_handle.tell()
        tag = self.read_string()
        if tag == 'Element': tag = 'Item'
        node = ET.Element(tag)
        self.read_int()
        attr_count = self.read_int()
        for _ in range(attr_count):
            attribute = self.read_attribute()
            if isinstance(attribute, str): node.text = attribute
            else: node.attrib.update(attribute)
        self.read_int()
        child_block = self.read_int()
        if child_block and child_block > 4:
            child_count = self.read_int()
            for _ in range(child_count):
                child = self.parse_node()
                node.append(child)
        self.file_handle.seek(start_position + node_size - 4)
        return node
    def parse(self): self.root = self.parse_node()

def bytes_to_xml(data):

    bp = BinaryParser(BytesIO(data))
    bp.parse()
    root = bp.root
    for el in root.iter():
        if el.text == '' and len(el) == 0: el.text = ' '
    ET.indent(root, space='   ')
    return ET.tostring(root, encoding='utf-8', xml_declaration=True)

def xml_to_bytes(node):

    if isinstance(node, (str, bytes)): node = ET.fromstring(node)
    def num(n): return n.to_bytes(4, 'little')
    def block(payload): return num(len(payload) + 4) + payload
    def attr(attr_id, value):
        raw = value.encode()
        return num(len(raw) + 8) + num(attr_id) + raw
    attrs = []
    for key, value in node.attrib.items():
        if key == 'Var': attrs.append(attr(6, 'JT' + {'Array': 'Arr', 'String': 'Pri'}.get(value, value)))
        elif key == 'Var_Raw': attrs.append(attr(6, value))
        elif key == 'Type': attrs.append(attr(8, 'Type' + value))
        elif key == 'Type_Raw': attrs.append(attr(8, value))
        else: attrs.append(attr(int(key), value))
    text = node.text
    if text and (not text.startswith('\n')) and (text.strip() or not len(node)): attrs.append(attr(5, 'V' + ('' if text == ' ' else text)))
    name = block(('Element' if node.tag == 'Item' else node.tag).encode())
    attr_data = b''.join(attrs)
    attr_block = num(len(attr_data) + 8) + num(len(attrs)) + attr_data + num(4)
    if len(node):
        children = b''.join((xml_to_bytes(child) for child in node))
        child_block = num(len(children) + 8) + num(len(node)) + children
    else: child_block = num(4)
    return block(name + attr_block + child_block)

def xml_bytes_to_bytes_data(xml_bytes, compress=False):
    binary_data = xml_to_bytes(xml_bytes)
    return k_compress(binary_data) if compress else binary_data

def _add_credit(root) -> None:
    if root.find('copyright') is not None: return
    box = ET.Element('copyright', {'Var': 'Array', 'Type': 'System.String[]'})
    for tag, val in (('Item', CREDIT_COPYRIGHT), ('Github', CREDIT_GITHUB), ('Discord', CREDIT_DISCORD), ('Author', CREDIT_AUTHOR)): ET.SubElement(box, tag, {'Var': 'String', 'Type': 'System.String'}).text = val
    pos = 0
    for i, ch in enumerate(list(root)):
        if ch.tag == 'ActorName':
            pos = i + 1
            break
    root.insert(pos, box)

def k_add_credit_if_actor(root):
    try:
        if root.find('ActorName') is not None: _add_credit(root)
    except Exception: pass
DATABIN_DIR = 'Databin'
_DB_Z = {}

def databin_prepare(root=DATABIN_DIR):
    global ZSTD_DICT
    ZSTD_DICT = zstd_dict()
    if zstd is None or not os.path.isdir(root): return 0
    done = 0
    for r, _, fs in os.walk(root):
        for fn in sorted(fs):
            p = os.path.normpath(os.path.join(r, fn))
            if p in _DB_Z: continue
            try:
                with open(p, 'rb') as f: data = f.read()
            except OSError: continue
            if data[:4] == b'MSES': continue
            pos = data.find(K_ZMAGIC, 0, 32)
            if pos < 0: continue
            dec = k_decompress(data)
            if dec is None:
                ui.warn('คลายบีบอัดไม่ได้ (เช็ค zstd_dict())', p)
                continue
            with open(p, 'wb') as f: f.write(dec)
            _DB_Z[p] = data[:pos]
            done += 1
            ui.editing(p, 'คลายบีบอัด', force=True)
    return done

def databin_restore_all():
    global ZSTD_DICT
    ZSTD_DICT = zstd_dict()
    done = 0
    for p, prefix in list(_DB_Z.items()):
        del _DB_Z[p]
        if not os.path.isfile(p): continue
        with open(p, 'rb') as f: data = f.read()
        if data[:4] == K_ZHEAD: continue
        out = k_pack_like(data, prefix)
        if k_decompress(out) != data: ui.warn('ตรวจย้อนกลับไม่ผ่าน', p)
        with open(p, 'wb') as f: f.write(out)
        done += 1
        ui.editing(p, 'บีบอัด zstd', force=True)
    return done
atexit.register(databin_restore_all)
_Z_INFO = {}
_INFO_XML = set()

def k_zdict_refresh():
    global ZSTD_DICT
    ZSTD_DICT = zstd_dict()

def k_pack_like(data, prefix):
    if prefix[:4] == K_ZHEAD and len(prefix) == 8: return k_compress(data)
    return prefix + get_compressor().compress(data)
K_HERO_NAME_RE = re.compile('^\\d{3}_[^/\\\\]+$')

class _HeroDirs:

    DIRS = ('.', os.path.join('Ages', 'Prefab_Characters', 'Prefab_Hero'), os.path.join('Prefab_Characters', 'Prefab_Hero'))
    PKGS = ((os.path.join('Resources', 'Ages', 'Prefab_Characters', 'Prefab_Hero'), '_Actions.pkg.bytes'), (os.path.join('Resources', 'Prefab_Characters'), '_Infos.pkg.bytes'))
    def __init__(self):
        self._names = set()
        self._pkg_done = set()
    def _scan(self):
        for base in self.DIRS:
            if os.path.isdir(base):
                for n in os.listdir(base):
                    if K_HERO_NAME_RE.match(n) and os.path.isdir(os.path.join(base, n)): self._names.add(n)
        if not os.path.isdir('Tasks'): return
        ids = {f[:3] for f in os.listdir('Tasks')}
        for base, tail in self.PKGS:
            for hid in ids:
                p = os.path.join(base, f'Actor_{hid}{tail}')
                if p in self._pkg_done or not os.path.isfile(p): continue
                self._pkg_done.add(p)
                try:
                    with zipfile.ZipFile(p, 'r') as zf:
                        for n in zf.namelist():
                            m = re.match('(?:Prefab_Hero/)?(\\d{3}_[^/]+)/', n)
                            if m: self._names.add(m.group(1))
                except zipfile.BadZipFile: pass
    def __iter__(self):
        self._scan()
        return iter(sorted(self._names))
heroes = _HeroDirs()
_DOLPHIN_L = ['                  ⠘⠻⣿⣿⣷⣶⣤⣀                        ', '                    ⠈⢻⣿⣿⣿⣿⣿⣦⣄                     ', '                     ⢠⣿⣿⣿⣿⣿⣿⣿⣿⣶⣶⣶⣶⣶⣶⣦⣤⣤⣀          ', '                   ⢀⣠⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣤⡀      ', '                ⢀⣤⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⡄    ', '              ⣠⣶⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣆   ', '            ⣀⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡀  ', '           ⣴⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠿⣿⣿⣿⣿⣿⣦⣄', '         ⢀⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⠿⠿⠿⠿⠿⠿⠿⠿⣿⣿⣿⣿⣿⠟⣿⣿⣿⣿⣿      ⠉⠛⠻⠿⠿', '        ⢀⣾⣿⣿⣿⣿⣿⡿⠟⠉        ⣠⣼⣿⡿⠟⠋⠁⢀⣿⣿⣿⡿⠃           ', '        ⣼⣿⣿⣿⣿⠟⠉          ⠈⠉⠁    ⢠⣾⠿⠿⠋             ', '       ⢰⣿⣿⣿⠟⠁                                     ', '       ⣾⣿⡟⠁                                       ', '      ⣠⣿⣿                                         ', '  ⢀⣴⣾⣿⣿⣿⣿⣷⣄                                       ', ' ⣰⣿⣿⣿⣿⣿⢿⣿⣿⣿⣆                                      ', '⣴⣿⠿⠛⠋⠉⠁ ⠙⠛⠻⣿⡆                                     ', '⡟⠁         ⠈⠇                                     ']
_DOLPHIN_L_T = ['                  00012254                        ', '                    100002333                     ', '                     1000111122222233222          ', '                   1000134444444445555445432      ', '                101233432222112223342334554432    ', '              112332311001000001231121111113322   ', '            112321000000000011101100133343211212  ', '           022100001356665433112355245655576433343', '         102110003555555666532444310000      43333', '        1021000013        1244432410001           ', '        1100001          132    22123             ', '       100001                                     ', '       0001                                       ', '      000                                         ', '  000000121                                       ', ' 00000100223                                      ', '1000241 21223                                     ', '12         23                                     ']
_DOLPHIN_S = ['            ⠈⠻⣿⣷⣶⣤⣀               ', '              ⢘⣿⣿⣿⣿⣷⣦⣤⣤⣤⣤⣄⣀⡀      ', '            ⣀⣤⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣤⡀   ', '         ⢀⣤⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣆  ', '        ⣴⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣄ ', '      ⢀⣾⣿⣿⣿⣿⣿⣿⠿⠿⣿⣿⣿⣿⣿⣿⡿⣿⣿⣿⡏⠉⠉⠉⠙⠻⠿⠿', '     ⢀⣾⣿⣿⣿⠟⠉     ⢠⠶⠿⠛⠉⢀⣿⣿⠟⠁       ', '     ⣼⣿⡿⠋             ⠉⠉⠁         ', '    ⢀⣿⠏                           ', ' ⢀⣠⣶⣾⣿⣦⡀                          ', '⢠⣾⣿⣿⠿⢿⣿⣷⡀                         ', '⡟⠉     ⠉⠇                         ']
_DOLPHIN_S_T = ['            0001233               ', '              10012122223222      ', '            1122333344445445432   ', '         21223211110013122222332  ', '        1221000111111122144443222 ', '      0121003566555334421124465343', '     2110003     2234331002       ', '     0000             223         ', '    100                           ', ' 1000021                          ', '000110223                         ', '11     13                         ']
CONTRIBUTORS = (('Discord:yumaji13', 'ยูมะ'), ('Discord:iamdumbassmanz', 'เฟิส'), ('Discord:shiro_inwza', 'ธี'))

def _rgb256(r, g, b):
    r, g, b = (max(0, min(255, int(v))) for v in (r, g, b))
    if abs(r - g) < 10 and abs(g - b) < 10:
        gray = (r + g + b) // 3
        if gray < 8: return 16
        if gray > 248: return 231
        return 232 + (gray - 8) * 24 // 247
    q = lambda v: 0 if v < 48 else 1 if v < 115 else (v - 35) // 40
    return 16 + 36 * q(r) + 6 * q(g) + q(b)

def _lerp(stops, t):
    t = max(0.0, min(1.0, t)) * (len(stops) - 1)
    i = min(int(t), len(stops) - 2)
    f = t - i
    a, b = (stops[i], stops[i + 1])
    return tuple((a[k] + (b[k] - a[k]) * f for k in range(3)))
_LOOP = [(255, 255, 140), (255, 236, 0), (255, 190, 0), (255, 236, 0)]
_DOLPHIN_GRAD = [(255, 255, 140), (255, 236, 0), (255, 190, 0), (255, 236, 0)]
_DONE_GRAD = [(255, 255, 140), (255, 236, 0), (255, 190, 0), (255, 236, 0)]
_BANNER_FONT = {'M': ('█▀▄▀█', '█ ▀ █'), 'O': ('█▀█', '█▄█'), 'D': ('█▀▄', '█▄▀'), 'S': ('█▀▀', '▄▄█'), 'K': ('█▄▀', '█ █'), 'I': ('█', '█'), 'N': ('█▄ █', '█ ▀█'), 'E': ('█▀▀', '██▄'), ' ': ('  ', '  ')}
_BIG = {'M': ['███╗   ███╗', '████╗ ████║', '██╔████╔██║', '██║╚██╔╝██║', '██║ ╚═╝ ██║', '╚═╝     ╚═╝'], 'O': [' ██████╗ ', '██╔═══██╗', '██║   ██║', '██║   ██║', '╚██████╔╝', ' ╚═════╝ '], 'D': ['██████╗ ', '██╔══██╗', '██║  ██║', '██║  ██║', '██████╔╝', '╚═════╝ '], 'S': ['███████╗', '██╔════╝', '███████╗', '╚════██║', '███████║', '╚══════╝'], 'K': ['██╗  ██╗', '██║ ██╔╝', '█████╔╝ ', '██╔═██╗ ', '██║  ██╗', '╚═╝  ╚═╝'], 'I': ['██╗', '██║', '██║', '██║', '██║', '╚═╝'], 'N': ['███╗   ██╗', '████╗  ██║', '██╔██╗ ██║', '██║╚██╗██║', '██║ ╚████║', '╚═╝  ╚═══╝'], 'E': ['███████╗', '██╔════╝', '█████╗  ', '██╔══╝  ', '███████╗', '╚══════╝'], ' ': ['   '] * 6}

class _UI:
    RESET = '\x1b[0m'
    WHITE, GREEN, RED, YELLOW = (231, 190, 203, 226)
    CYAN, MAGENTA, VIOLET, BLUE, ORANGE = (227, 220, 214, 221, 214)
    LGREEN, LYELLOW, LRED, LCYAN = (228, 229, 217, 230)
    DIM = 246
    NEB = [_rgb256(*_lerp(_LOOP, k / 23)) for k in range(24)]
    RB = NEB
    OPT = [226, 220, 228, 214, 229]
    SPIN = '⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏'
    STAR = '✦✧·*˚+'
    STAGES = 19
    LABEL_COLOR = {'Edit': 226, 'Decompression': 228, 'Compress': 220, 'Copy': 229, 'Move': 214}
    def __init__(self):
        if os.name == 'nt':
            try: os.system('')
            except Exception: pass
        self.color = not os.environ.get('NO_COLOR')
        try: self.tty = sys.stdout.isatty()
        except Exception: self.tty = False
        self.truecolor = os.environ.get('COLORTERM', '').lower() in ('truecolor', '24bit') or bool(os.environ.get('WT_SESSION'))
        sz = shutil.get_terminal_size((56, 24))
        self.w = max(30, sz.columns)
        self.h = sz.lines
        self.i = 0
        self.n_files = 0
        self._last = 0.0
        self._active = False
        self.t0 = time.time()
    def _fg(self, col):
        if isinstance(col, int): return f'\x1b[1;38;5;{col}m'
        r, g, b = (max(0, min(255, int(v))) for v in col)
        if self.truecolor: return f'\x1b[1;38;2;{r};{g};{b}m'
        return f'\x1b[1;38;5;{_rgb256(r, g, b)}m'
    def c(self, code, text): return f'{self._fg(code)}{text}{self.RESET}' if self.color else text
    def badge(self, text, code):
        if not self.color: return f'[{text}]'
        return f'\x1b[1;38;5;16;48;5;{code}m {text} {self.RESET}'
    def grad(self, text, stops=None, shift=0.0, span=None):
        if not self.color: return text
        stops = stops or _LOOP
        n = max(1, span or len(text))
        out = []
        for i, ch in enumerate(text):
            if ch == ' ':
                out.append(ch)
                continue
            out.append(self._fg(_lerp(stops, (i / n + shift) % 1.0)) + ch)
        return ''.join(out) + self.RESET
    def rainbow(self, text, shift=0): return self.grad(text, shift=shift / 24.0)
    def starline(self, n=None, density=0.14):
        n = n or min(self.w - 2, 48)
        out = []
        for _ in range(n):
            if random.random() < density: out.append(self.c(random.choice(self.NEB), random.choice(self.STAR)))
            else: out.append(' ')
        return ''.join(out)
    def clear_line(self):
        if self._active:
            sys.stdout.write('\r\x1b[K')
            self._active = False
    def clear(self):
        self.clear_line()
        sys.stdout.write('\x1b[2J\x1b[3J\x1b[H')
        sys.stdout.flush()
    def _w(self, s=''):
        self.clear_line()
        sys.stdout.write(s + '\n')
        sys.stdout.flush()
    def tag(self, label, code): return self.badge(f'{label:^5}', code)
    def log(self, label, code, msg, path=None, mcode=None):
        mcode = mcode or code
        ts = self.c(238, time.strftime('%H:%M:%S')) + self.c(self.DIM, '│')
        line = ts + self.tag(label, code) + ' ' + self.c(mcode, msg)
        if path:
            p = str(path)
            if len(p) + len(msg) + 20 <= self.w: line += ' ' + self.c(self.DIM, p)
            else: line += '\n' + ' ' * 11 + self.c(self.DIM, '↳ ' + p)
        self._w(line)
    def info(self, msg, path=None): self.log('INFO', self.GREEN, msg, path, self.LGREEN)
    def warn(self, msg, path=None): self.log('WARN', self.YELLOW, msg, path, self.LYELLOW)
    def error(self, msg, path=None): self.log('ERROR', self.RED, msg, path, self.LRED)
    def ok(self, msg, path=None): self.info(msg, path)
    def skin(self, skin_py): self._w(self.c(238, time.strftime('%H:%M:%S')) + self.c(self.DIM, '│') + self.tag('SKIN', self.CYAN) + ' ' + self.c(self.LCYAN, 'Skin(s) ') + self.c(self.DIM, '▸ ') + self.c(self.YELLOW, str(skin_py)))
    def box_w(self): return min(self.w - 2, 46)
    def box_top(self, shift=0.0, title=None):
        w = self.box_w()
        if title:
            head = '╭━◢ ' + title + ' ◣'
            return self.grad(head + '━' * max(2, w - len(head)), shift=shift)
        return self.grad('╭' + '━' * (w - 1), shift=shift)
    def box_bot(self, shift=0.3): return self.grad('╰' + '━' * (self.box_w() - 1), shift=shift)
    def bar(self): return self.c(self.VIOLET, '┃')
    def panel(self, title, rows, sub=None, err=''):
        bar = self.bar()
        self._w(self.starline())
        self._w(self.box_top())
        self._w(bar + ' ' + self.c(self.MAGENTA, '◢ ') + self.grad(title, span=max(8, len(title))) + self.c(self.MAGENTA, ' ◣'))
        if sub: self._w(bar + ' ' + sub)
        self._w(bar)
        for row in rows:
            key, code, text = (row[0], row[1], row[2])
            self._w(bar + '  ' + self.badge(key, code) + ' ' + self.c(self.WHITE, text))
            if len(row) > 3 and row[3]: self._w(bar + '      ' + self.c(self.DIM, '└ ' + row[3]))
        self._w(self.box_bot())
        if err: self.error(err)
    def select_panel(self, base_id, hero, opts, idx, total, err=''):
        sub = self.c(self.LCYAN, 'สกิน ') + self.c(self.YELLOW, str(base_id)) + (self.c(self.DIM, '  ·  ') + self.c(self.LGREEN, hero) if hero else '') + self.c(self.DIM, '  ') + self.c(self.CYAN, f'[{idx}/{total}]')
        rows = [(str(n), self.OPT[(n - 1) % len(self.OPT)], '◆▮ ' + name) for n, name in enumerate(opts, 1)]
        rows.append(('0', self.ORANGE, 'ข้าม  (กด Enter)'))
        self.panel('โหมดเลือกสี  S E L E C T', rows, sub, err)
    def prompt(self, label='เลือกหมายเลข'): return self.c(self.MAGENTA, f'  ➤ {label} ') + self.c(self.CYAN, '▸ ')
    def select_done(self, label):
        self._w(self.c(238, time.strftime('%H:%M:%S')) + self.c(self.DIM, '│') + self.tag('LOCK', self.GREEN) + ' ' + self.c(self.LGREEN, 'เลือกแล้ว ') + self.c(self.DIM, '▸ ') + self.c(self.YELLOW, label))
        time.sleep(0.6)
    def stage(self, name):
        self.i += 1
        pct = min(1.0, self.i / self.STAGES)
        bw = max(10, min(32, self.w - 18))
        fill = int(round(bw * pct))
        el = time.time() - self.t0
        if self.color:
            bar = self.grad('━' * fill, span=bw) + self.c(238, '─' * (bw - fill))
            dots = self.grad('●' * self.i, span=self.STAGES) + self.c(238, '○' * (self.STAGES - self.i))
        else:
            bar = '#' * fill + '-' * (bw - fill)
            dots = '*' * self.i + '.' * (self.STAGES - self.i)
        self._w()
        self._w(self.c(self.MAGENTA, '▌') + self.badge(f'{self.i:02d}/{self.STAGES:02d}', self.CYAN) + ' ' + self.c(self.WHITE, name))
        self._w(f'  {bar} ' + self.c(self.CYAN, f'{int(pct * 100):>3}%') + self.c(self.DIM, f'  {el:0.0f}s'))
        line3 = '  ' + dots
        if self.w >= 52:
            rate = self.n_files / max(el, 0.1)
            line3 += self.c(self.DIM, f'  ◈ {self.n_files} ไฟล์ · {rate:0.1f}/s')
        self._w(line3)
    @staticmethod
    def _label(verb):
        if 'คลายบีบอัด' in verb or 'แตกไฟล์' in verb or 'bytes→xml' in verb: return 'Decompression'
        if 'บีบอัด' in verb: return 'Compress'
        if 'คัดลอก' in verb: return 'Copy'
        if 'ย้าย' in verb: return 'Move'
        return 'Edit'
    def editing(self, path, verb='แก้ไข', force=False):
        self.n_files += 1
        label = self._label(verb)
        now = time.time()
        if label == 'Edit' and (not force) and (now - self._last < 0.04): return
        self._last = now
        name = os.path.basename(str(path).rstrip('/\\')) or str(path)
        ts = time.strftime('%H:%M:%S')
        room = max(8, self.w - (2 + 6 + 14 + 2 + len(ts) + 3))
        if len(name) > room: name = '…' + name[-(room - 1):]
        spin = self.SPIN[self.n_files % len(self.SPIN)]
        line = self.c(self.MAGENTA, spin) + ' ' + self.c(238, f'#{self.n_files:04d} ') + self.c(self.LABEL_COLOR.get(label, self.YELLOW), label.ljust(13)) + self.c(self.DIM, ' │ ') + self.c(self.CYAN, ts) + self.c(self.DIM, ' │ ') + self.c(self.LGREEN, name)
        if not self.tty:
            self._w(line)
            return
        sys.stdout.write('\r\x1b[K' + line)
        sys.stdout.flush()
        self._active = True
    def _big_rows(self, text): return [''.join((_BIG[ch][r] for ch in text)) for r in range(6)]
    def _small_rows(self, text):
        r1, r2 = ([], [])
        for ch in text:
            g = _BANNER_FONT.get(ch, _BANNER_FONT[' '])
            r1.append(g[0])
            r2.append(g[1])
        return [' '.join(r1), ' '.join(r2)]
    def _grad_rows(self, rows, shift=0.0, glitch=0.0, stops=None):
        stops = stops or _LOOP
        n = max((len(r) for r in rows)) or 1
        out = []
        for y, r in enumerate(rows):
            if not self.color:
                out.append(r)
                continue
            cells = []
            for x, ch in enumerate(r):
                if ch == ' ':
                    cells.append(' ')
                    continue
                if glitch and random.random() < glitch: ch = random.choice('▒░▓╬▚▞')
                cells.append(self._fg(_lerp(stops, (x / n + shift + y * 0.035) % 1.0)) + ch)
            out.append(''.join(cells) + self.RESET)
        return out
    def _show_rows(self, rows, W, rounds, stops=None, glitch0=0.35):
        bw = max((len(r) for r in rows))
        pad = ' ' * max(0, (W - bw) // 2)
        H = len(rows)
        for k in range(rounds):
            if k: sys.stdout.write(f'\x1b[{H}A')
            gl = max(0.0, glitch0 - k * 0.03) if rounds > 1 else 0.0
            fr = self._grad_rows(rows, shift=k * 0.05, glitch=gl, stops=stops)
            sys.stdout.write('\n'.join((pad + r for r in fr)) + '\n')
            sys.stdout.flush()
            if self.tty and rounds > 1: time.sleep(0.045)
    _FONT3D = {'M': ('███╗   ███╗', '████╗ ████║', '██╔████╔██║', '██║╚██╔╝██║', '██║ ╚═╝ ██║', '╚═╝     ╚═╝'), 'O': (' ██████╗ ', '██╔═══██╗', '██║   ██║', '██║   ██║', '╚██████╔╝', ' ╚═════╝ '), 'D': ('██████╗ ', '██╔══██╗', '██║  ██║', '██║  ██║', '██████╔╝', '╚═════╝ '), 'S': ('███████╗', '██╔════╝', '███████╗', '╚════██║', '███████║', '╚══════╝'), 'K': ('██╗  ██╗', '██║ ██╔╝', '█████╔╝ ', '██╔═██╗ ', '██║  ██╗', '╚═╝  ╚═╝'), 'I': ('██╗', '██║', '██║', '██║', '██║', '╚═╝'), 'N': ('███╗   ██╗', '████╗  ██║', '██╔██╗ ██║', '██║╚██╗██║', '██║ ╚████║', '╚═╝  ╚═══╝')}
    def _cube(self):

        if not (self.tty and self.color): return
        V = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
        E = [(a, b) for a in range(8) for b in range(a + 1, 8) if sum((V[a][k] != V[b][k] for k in range(3))) == 1]
        W, H = (30, 11)
        for f in range(24):
            a, b = (f * 0.13, f * 0.09)
            P = []
            for x, y, z in V:
                x, z = (x * _hs_math.cos(a) - z * _hs_math.sin(a), x * _hs_math.sin(a) + z * _hs_math.cos(a))
                y, z = (y * _hs_math.cos(b) - z * _hs_math.sin(b), y * _hs_math.sin(b) + z * _hs_math.cos(b))
                k = 3.6 / (4.4 + z)
                P.append((W / 2 + x * k * 7, H / 2 + y * k * 3.4, z))
            G = [[' '] * W for _ in range(H)]
            for i, j in E:
                for t in range(17):
                    x, y, z = (P[i][n] + (P[j][n] - P[i][n]) * t / 16 for n in range(3))
                    if 0 <= int(x) < W and 0 <= int(y) < H: G[int(y)][int(x)] = '█' if z < -0.4 else '▓' if z < 0.5 else '░'
            if f: sys.stdout.write(f'\x1b[{H}A')
            for row in G: sys.stdout.write('  ' + self.c(226, ''.join(row)) + '\n')
            sys.stdout.flush()
            time.sleep(0.05)
        sys.stdout.write(f'\x1b[{H}A\x1b[J')
    def _word3d(self, word, shine, width):
        rows = [''.join((self._FONT3D[ch][r] for ch in word)) for r in range(6)]
        lines = []
        for y, row in enumerate(rows):
            line = ' ' * ((width - len(row)) // 2)
            for x, ch in enumerate(row):
                if ch == '█':
                    hot = abs(x + y - shine) < 3
                    line += self.c(231 if hot else (229, 228, 227, 226, 220, 220)[y], ch)
                elif ch != ' ': line += self.c(136, ch)
                else: line += ' '
            lines.append(line)
        return lines
    def _banner(self, W):
        self._cube()
        words = ('MOD', 'SKIN')
        width = max((sum((len(self._FONT3D[c][0]) for c in w)) for w in words))
        if self.w < width:
            print(self.c(226, '◆ MOD SKIN ◆'))
            return
        pad = ' ' * ((min(max(W, width), self.w) - width) // 2)
        frames = range(-4, width + 12, 3) if self.tty and self.color else (-99,)
        total = 0
        for n, shine in enumerate(frames):
            out = [pad + ln for w in words for ln in self._word3d(w, shine, width)]
            if n: sys.stdout.write(f'\x1b[{total}A')
            sys.stdout.write('\n'.join(out) + '\n')
            sys.stdout.flush()
            total = len(out)
            if self.tty: time.sleep(0.04)
        tag = '◆ AOV SKIN TOOL V1.2.0 ◆'
        print(' ' * max(0, len(pad) + (width - len(tag)) // 2) + self.c(226, tag))
    def _boot_scan(self):
        if not (self.tty and self.color): return
        bw = 24
        for k in range(bw + 1):
            fill = k
            bar = self.grad('▰' * fill, span=bw) + self.c(238, '▱' * (bw - fill))
            sys.stdout.write('\r\x1b[K  ' + self.c(self.MAGENTA, '◈ ') + self.c(self.WHITE, 'INITIALIZING ') + bar + ' ' + self.c(self.CYAN, f'{int(k / bw * 100):>3}%'))
            sys.stdout.flush()
            time.sleep(0.018)
        sys.stdout.write('\r\x1b[K')
        sys.stdout.flush()
    def confetti(self, lines=2):
        n = min(self.w - 2, 56)
        frames = 8 if self.tty and self.color else 1
        for k in range(frames):
            if k: sys.stdout.write(f'\x1b[{lines}A')
            for _ in range(lines): sys.stdout.write(self.starline(n, density=0.1 + 0.04 * k) + '\n')
            sys.stdout.flush()
            if self.tty: time.sleep(0.07)
    def hud(self):
        import platform
        mode = str(globals().get('_COVER_MODE', '2')).strip()
        try: skins = len({os.path.splitext(f)[0] for f in os.listdir('Tasks') if f.lower().endswith('.jpg')})
        except Exception: skins = '-'
        cells = [('PY', platform.python_version()), ('OS', platform.system() or '-'), ('TERM', f'{self.w}x{self.h}'), ('COLOR', 'TRUECOLOR' if self.truecolor else '256' if self.color else 'MONO'), ('SKINS', str(skins)), ('LOBBY', 'ANIMATED' if mode == '1' else 'STATIC')]
        bar = self.bar()
        colw = max(14, (self.box_w() - 4) // 2)
        print(self.box_top(0.1, 'S Y S T E M'))
        for k in range(0, len(cells), 2):
            row = bar + ' '
            for key, val in cells[k:k + 2]:
                cell = f'◈ {key:<5} {val}'
                row += self.c(self.CYAN, '◈ ') + self.c(self.DIM, f'{key:<5} ') + self.c(self.YELLOW, val) + ' ' * max(1, colw - len(cell))
            print(row)
        print(self.box_bot(0.4))
    def finish(self, zip_name):
        el = time.time() - self.t0
        bar = self.bar()
        size = ''
        try: size = f'{os.path.getsize(str(zip_name)) / 1048576:0.2f} MB'
        except Exception: pass
        rate = self.n_files / max(el, 0.1)
        self._w()
        self.confetti()
        big = self._big_rows('DONE') if self.w >= 38 else self._small_rows('DONE')
        self._show_rows(big, max(len(big[0]), 0), 14 if self.tty and self.color else 1, stops=_DONE_GRAD, glitch0=0.25)
        self._w(self.box_top(0.1, 'C O M P L E T E'))
        self._w(bar + ' ' + self.c(self.GREEN, '✔ ') + self.c(self.LGREEN, 'เสร็จสมบูรณ์'))
        self._w(bar)
        self._w(bar + ' ' + self.c(self.CYAN, '▸ ไฟล์ผลลัพธ์  ') + self.c(self.WHITE, str(zip_name)))
        stats = [('ไฟล์ที่แก้/เขียน', f'{self.n_files} ครั้ง'), ('เวลาที่ใช้', f'{el:0.1f} วินาที'), ('ความเร็วเฉลี่ย', f'{rate:0.1f} ไฟล์/วินาที')]
        if size: stats.append(('ขนาด ZIP', size))
        for k, v in stats: self._w(bar + ' ' + self.c(self.CYAN, f'▸ {k}  ') + self.c(self.YELLOW, v))
        self._w(bar + ' ' + self.c(self.DIM, '© ' + CREDIT_COPYRIGHT))
        self._w(self.box_bot(0.5))
        self.confetti()
    def _dolphin_data(self):
        rows, tones = (_DOLPHIN_L, _DOLPHIN_L_T) if self.w >= 54 else (_DOLPHIN_S, _DOLPHIN_S_T)
        W = max((len(r) for r in rows))
        return ([r.ljust(W) for r in rows], [t.ljust(W, '0') for t in tones])
    def _starfield(self, rows, density=0.05):
        H, W = (len(rows), len(rows[0]))
        field = {}
        for y in range(H):
            for x in range(W):
                if rows[y][x] == ' ' and random.random() < density: field[x, y] = (_lerp(_LOOP, random.random()), random.choice('·˚✧*'))
        return field
    def _frame(self, rows, tones, t, stars):
        H, W = (len(rows), len(rows[0]))
        period = W + 3 * H + 14
        out = []
        for y in range(H):
            line = []
            for x in range(W):
                ch = rows[y][x]
                if ch == ' ':
                    st = stars.get((x, y))
                    line.append(self._fg(st[0]) + st[1] if st else ' ')
                    continue
                tv = int(tones[y][x]) if tones[y][x].isdigit() else 3
                phase = (x + 3 * y - 2 * t) % period
                hl = max(0.0, 1 - abs(phase - period / 2) / 5)
                base = _lerp(_DOLPHIN_GRAD, x / W * 0.8 + y / H * 0.2)
                k = min(1.0, 0.5 + 0.08 * tv)
                col = tuple((v * k for v in base))
                if hl: col = tuple((v + (255 - v) * hl * 0.85 for v in col))
                line.append(self._fg(col) + ch)
            out.append(line)
        return out
    def _sparkle(self, cells, rows, n=4):
        H, W = (len(rows), len(rows[0]))
        for _ in range(n):
            x, y = (random.randrange(W), random.randrange(H))
            if rows[y][x] != ' ': cells[y][x] = self._fg(_lerp(_LOOP, random.random())) + random.choice('✦✧*+')
        return cells
    def intro(self):
        rows, tones = self._dolphin_data()
        H, W = (len(rows), len(rows[0]))
        print()
        self._boot_scan()
        print(self.starline(min(self.w - 2, max(W, 40))))
        if not self.color:
            for r in rows: print(r.rstrip())
        else:
            field = self._starfield(rows)
            keys = list(field)
            frames = 26 if self.tty else 1
            for t in range(frames):
                cur = {k: field[k] for k in keys if random.random() < 0.8}
                cx, cy = (W - 1 - 2 * t, t // 2)
                for dx, col, chh in ((0, (255, 255, 255), '✦'), (1, (0, 240, 255), '·'), (2, (70, 140, 255), '·'), (3, (60, 80, 200), '·')):
                    x = cx + dx
                    if 0 <= x < W and 0 <= cy < H and (rows[cy][x] == ' '): cur[x, cy] = (col, chh)
                cells = self._sparkle(self._frame(rows, tones, t, cur), rows)
                if t: sys.stdout.write(f'\x1b[{H}A')
                sys.stdout.write('\n'.join((''.join(r) + self.RESET for r in cells)) + '\n')
                sys.stdout.flush()
                if self.tty: time.sleep(0.05)
        self._banner(W)
        sub = '✦ ˚ · S P A C E   E D I T I O N · ˚ ✦'
        print(' ' * max(0, (W - len(sub)) // 2) + self.c(self.VIOLET, sub))
        self.hud()
        self._credits(W)
    def _typewriter(self, text, code):
        if not self.tty:
            sys.stdout.write(self.c(code, text) + '\n')
            return
        for ch in text:
            sys.stdout.write(self.c(code, ch))
            sys.stdout.flush()
            time.sleep(0.004)
        sys.stdout.write('\n')
    def _credits(self, W):
        bar = self.bar()
        print(self.box_top(0.2, 'C R E D I T S'))
        for code, text in ((self.YELLOW, '© ' + CREDIT_COPYRIGHT), (self.CYAN, '✎ ผู้จัดทำ : ' + CREDIT_AUTHOR), (self.BLUE, '⌥ GitHub   : ' + CREDIT_GITHUB), (self.MAGENTA, '☄ Discord  : ' + CREDIT_DISCORD)):
            sys.stdout.write(bar + ' ')
            self._typewriter(text, code)
        print(bar)
        print(bar + ' ' + self.c(self.VIOLET, '✦ ผู้มีส่วนพัฒนา Project ดังกล่าวนี้'))
        wd = max((len(a) for a, _ in CONTRIBUTORS))
        for acc, nick in CONTRIBUTORS: print(bar + '  ' + self.c(self.CYAN, '❯') + ' ' + self.c(self.GREEN, acc.ljust(wd)) + ' ' + self.c(self.DIM, '│') + ' ' + self.c(self.YELLOW, nick))
        print(bar)
        print(bar + ' ' + self.c(self.ORANGE, 'โหมดส่วนตัว • ไฟล์ทำงานเฉพาะเครื่องคุณ'))
        print(self.box_bot(0.6))
ui = _UI()

def _die(msg, path=None):
    ui.error(msg, path)
    raise SystemExit(1)

def _install_hooks():
    real_open = builtins.open
    real_print = builtins.print
    def k_open(file, mode='r', *a, **k):
        try:
            if isinstance(file, (str, os.PathLike)) and any((ch in str(mode) for ch in 'wax+')): ui.editing(os.fspath(file), 'แก้ไข')
        except Exception: pass
        return real_open(file, mode, *a, **k)
    def k_print(*a, **k):
        ui.clear_line()
        return real_print(*a, **k)
    builtins.open = k_open
    builtins.print = k_print
    real_copy2 = shutil.copy2
    real_move = shutil.move
    def k_copy2(src, dst, *a, **k):
        ui.editing(str(dst), 'คัดลอก')
        return real_copy2(src, dst, *a, **k)
    def k_move(src, dst, *a, **k):
        ui.editing(str(dst), 'ย้าย')
        return real_move(src, dst, *a, **k)
    shutil.copy2 = k_copy2
    shutil.move = k_move
    real_extract = zipfile.ZipFile.extractall
    real_write = zipfile.ZipFile.write
    def k_extract(self, path=None, members=None, pwd=None):
        ui.editing(str(getattr(self, 'filename', 'zip')), 'แตกไฟล์')
        return real_extract(self, path, members, pwd)
    def k_zwrite(self, filename, arcname=None, *a, **k):
        ui.editing(str(arcname or filename), 'บีบอัด')
        return real_write(self, filename, arcname, *a, **k)
    zipfile.ZipFile.extractall = k_extract
    zipfile.ZipFile.write = k_zwrite
_install_hooks()

class _RamFS:
    REAL_TOP = {'Resources', 'Tasks', 'PACKS_MODSKINS', '__pycache__', 'AOV_TH', 'modtool'}
    ISO_TOPS = {'Ages', 'AssetRefs', 'Databin', 'Prefab_Characters', 'Thanos', 'Languages', 'assetbundle', 'resourceverificationinfosetall.assetbundle'}
    HERO_RE = re.compile('^\\d{2,3}_')
    def __init__(self, bases, script_name):
        self.bases = []
        for b in bases:
            b = os.path.normpath(os.path.abspath(b))
            if b not in self.bases: self.bases.append(b)
        self.root = self.bases[0]
        self.script_name = script_name
        self.files = {}
        self.mtimes = {}
        self.dirs = set()
        self.children = {}
        self.canon = {}
        self.real = {}
    def abs_(self, p):
        p = os.fspath(p)
        if isinstance(p, bytes): p = os.fsdecode(p)
        if not os.path.isabs(p): p = os.path.join(self.root, p)
        a = os.path.normpath(p)
        if self.kind(a) in ('iso', 'ovl'): return self._canon(a)
        return a
    def _canon(self, a):
        c = self.canon.get(a.lower())
        if c is not None: return c
        parent = os.path.dirname(a)
        if parent != a and self.kind(parent) in ('iso', 'ovl'): return os.path.join(self._canon(parent), os.path.basename(a))
        return a
    def kind(self, a):
        for b in self.bases:
            if a == b: return 'base'
            if a.startswith(b + os.sep):
                top = a[len(b) + 1:].split(os.sep, 1)[0]
                if top in self.REAL_TOP or top.startswith('.') or top == self.script_name: return 'real'
                if top in self.ISO_TOPS or self.HERO_RE.match(top): return 'iso'
                return 'ovl'
        return 'real'
    def is_ram(self, a): return self.kind(a) in ('iso', 'ovl')
    def _add_child(self, d, name): self.children.setdefault(d, set()).add(name)
    def mkdirs(self, a):
        while True:
            k = self.kind(a)
            if k not in ('iso', 'ovl') or a in self.dirs: return
            self.dirs.add(a)
            self.canon[a.lower()] = a
            self.mtimes.setdefault(a, time.time())
            parent = os.path.dirname(a)
            self._add_child(parent, os.path.basename(a))
            a = parent
    def put(self, a, data):
        self.mkdirs(os.path.dirname(a))
        self.files[a] = bytes(data)
        self.canon[a.lower()] = a
        self.mtimes[a] = time.time()
        self._add_child(os.path.dirname(a), os.path.basename(a))
    def drop_file(self, a):
        self.files.pop(a, None)
        self.mtimes.pop(a, None)
        if a not in self.dirs: self.canon.pop(a.lower(), None)
        ch = self.children.get(os.path.dirname(a))
        if ch: ch.discard(os.path.basename(a))
    def drop_tree(self, a):
        pre = a + os.sep
        for f in [f for f in self.files if f.startswith(pre)]:
            self.files.pop(f, None)
            self.mtimes.pop(f, None)
            self.canon.pop(f.lower(), None)
        for d in [d for d in self.dirs if d == a or d.startswith(pre)]:
            self.dirs.discard(d)
            self.mtimes.pop(d, None)
            self.canon.pop(d.lower(), None)
            self.children.pop(d, None)
        self.drop_file(a)
        ch = self.children.get(os.path.dirname(a))
        if ch: ch.discard(os.path.basename(a))
    def is_file(self, a):
        if a in self.files: return True
        return self.kind(a) in ('real', 'base', 'ovl') and self.real['isfile'](a)
    def is_dir(self, a):
        if a in self.dirs: return True
        return self.kind(a) in ('real', 'base', 'ovl') and self.real['isdir'](a)
    def exists(self, a): return a in self.files or a in self.dirs or (self.kind(a) != 'iso' and self.real['exists'](a))
    def ls(self, a):
        k = self.kind(a)
        names = set(self.children.get(a, ()))
        if k == 'iso':
            if a not in self.dirs: raise FileNotFoundError(_errno.ENOENT, os.strerror(_errno.ENOENT), a)
            return sorted(names)
        real_ok = self.real['isdir'](a)
        if k == 'base':
            if real_ok: names |= {n for n in self.real['listdir'](a) if n not in self.ISO_TOPS and (not self.HERO_RE.match(n))}
        elif real_ok: names |= set(self.real['listdir'](a))
        elif a not in self.dirs: raise FileNotFoundError(_errno.ENOENT, os.strerror(_errno.ENOENT), a)
        return sorted(names)
    def read_any(self, p):
        a = self.abs_(p)
        if a in self.files: return self.files[a]
        if self.kind(a) == 'iso': raise FileNotFoundError(_errno.ENOENT, os.strerror(_errno.ENOENT), os.fspath(p))
        with self.real['open'](a, 'rb') as fh: return fh.read()
    def write_any(self, p, data):
        a = self.abs_(p)
        if self.is_ram(a): self.put(a, data)
        else:
            with self.real['open'](a, 'wb') as fh: fh.write(data)
    def stat_result(self, a):
        now = self.mtimes.get(a, time.time())
        if a in self.files: mode, size = (_stat.S_IFREG | 420, len(self.files[a]))
        else: mode, size = (_stat.S_IFDIR | 493, 0)
        return os.stat_result((mode, 0, 0, 1, 0, 0, size, now, now, now))

class _RFile(BytesIO):
    def __init__(self, fs, a, init=b'', writable=False, name=''):
        super().__init__(init)
        self._fs, self._a, self._wr = (fs, a, writable)
        self.name = name
    def close(self):
        if not self.closed and self._wr: self._fs.put(self._a, self.getvalue())
        super().close()

class _DE:
    def __init__(self, fs, d, name): self.name, self.path, self._fs = (name, os.path.join(d, name), fs)
    def is_dir(self, follow_symlinks=True): return os.path.isdir(self.path)
    def is_file(self, follow_symlinks=True): return os.path.isfile(self.path)
    def is_symlink(self): return False
    def stat(self, follow_symlinks=True): return os.stat(self.path)
    def __fspath__(self): return self.path

class _ScanIter:
    def __init__(self, entries): self._it = iter(entries)
    def __iter__(self): return self
    def __next__(self): return next(self._it)
    def __enter__(self): return self
    def __exit__(self, *a): return False
    def close(self): pass

def _install_ramfs():
    here = os.path.dirname(os.path.abspath(__file__))
    fs = _RamFS([os.getcwd(), here], os.path.basename(os.path.abspath(__file__)))
    R = fs.real
    R['open'] = builtins.open
    R['isfile'], R['isdir'], R['exists'] = (os.path.isfile, os.path.isdir, os.path.exists)
    R['listdir'], R['scandir'], R['walk'] = (os.listdir, os.scandir, os.walk)
    R['makedirs'], R['mkdir'], R['rmdir'] = (os.makedirs, os.mkdir, os.rmdir)
    R['remove'], R['rename'], R['replace'] = (os.remove, os.rename, os.replace)
    R['stat'], R['lstat'] = (os.stat, os.lstat)
    R['getsize'], R['getmtime'] = (os.path.getsize, os.path.getmtime)
    R['glob'] = glob.glob
    R['copy2'], R['copy'], R['copyfile'] = (shutil.copy2, shutil.copy, shutil.copyfile)
    R['copytree'], R['move'], R['rmtree'] = (shutil.copytree, shutil.move, shutil.rmtree)
    P = _pathlib.Path
    for n in ('exists', 'is_file', 'is_dir', 'read_bytes', 'write_bytes', 'read_text', 'write_text', 'unlink', 'mkdir', 'iterdir', 'rename', 'stat', 'open', 'touch'): R['P.' + n] = getattr(P, n)
    def nf(p): return FileNotFoundError(_errno.ENOENT, os.strerror(_errno.ENOENT), os.fspath(p))
    def vopen(file, mode='r', buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None):
        if not isinstance(file, (str, os.PathLike)): return R['open'](file, mode, buffering, encoding, errors, newline, closefd, opener)
        a = fs.abs_(file)
        if not fs.is_ram(a): return R['open'](file, mode, buffering, encoding, errors, newline, closefd, opener)
        m = str(mode)
        binary = 'b' in m
        plus = '+' in m
        exists_here = a in fs.files
        if 'x' in m and (exists_here or (fs.kind(a) == 'ovl' and R['isfile'](a))): raise FileExistsError(_errno.EEXIST, os.strerror(_errno.EEXIST), os.fspath(file))
        if fs.is_dir(a): raise IsADirectoryError(_errno.EISDIR, os.strerror(_errno.EISDIR), os.fspath(file))
        if 'r' in m:
            data = fs.read_any(file)
            writable = plus
            init = data
        elif 'a' in m:
            init = fs.files.get(a)
            if init is None: init = fs.read_any(file) if fs.kind(a) == 'ovl' and R['isfile'](a) else b''
            writable = True
        else: init, writable = (b'', True)
        if writable:
            ui.editing(os.fspath(file), 'แก้ไข')
            if 'r' not in m: fs.put(a, init)
        f = _RFile(fs, a, init, writable, os.fspath(file))
        if 'a' in m: f.seek(0, 2)
        if binary: return f
        enc = encoding or _locale.getpreferredencoding(False)
        return io.TextIOWrapper(f, encoding=enc, errors=errors, newline=newline, write_through=True)
    builtins.open = vopen
    io.open = vopen
    def v_listdir(path='.'):
        a = fs.abs_(path)
        if fs.kind(a) == 'real': return R['listdir'](path)
        return fs.ls(a)
    def v_scandir(path='.'):
        a = fs.abs_(path)
        if fs.kind(a) == 'real': return R['scandir'](path)
        d = os.fspath(path)
        return _ScanIter([_DE(fs, d, n) for n in fs.ls(a)])
    def v_walk(top, topdown=True, onerror=None, followlinks=False):
        a = fs.abs_(top)
        if fs.kind(a) == 'real':
            yield from R['walk'](top, topdown, onerror, followlinks)
            return
        t = os.fspath(top)
        try: names = fs.ls(a)
        except OSError as e:
            if onerror: onerror(e)
            return
        dirs = [n for n in names if fs.is_dir(os.path.join(a, n))]
        files = [n for n in names if n not in dirs]
        if topdown:
            yield (t, dirs, files)
            for d in dirs: yield from v_walk(os.path.join(t, d), topdown, onerror, followlinks)
        else:
            for d in dirs: yield from v_walk(os.path.join(t, d), topdown, onerror, followlinks)
            yield (t, dirs, files)
    def v_makedirs(name, mode=511, exist_ok=False):
        a = fs.abs_(name)
        if not fs.is_ram(a): return R['makedirs'](name, mode, exist_ok)
        if fs.is_dir(a) and (not exist_ok): raise FileExistsError(_errno.EEXIST, os.strerror(_errno.EEXIST), os.fspath(name))
        fs.mkdirs(a)
    def v_mkdir(path, mode=511, *a_, **k_):
        a = fs.abs_(path)
        if not fs.is_ram(a): return R['mkdir'](path, mode, *a_, **k_)
        if fs.is_dir(a): raise FileExistsError(_errno.EEXIST, os.strerror(_errno.EEXIST), os.fspath(path))
        fs.mkdirs(a)
    def v_rmdir(path, *a_, **k_):
        a = fs.abs_(path)
        if not fs.is_ram(a): return R['rmdir'](path, *a_, **k_)
        if a not in fs.dirs: raise nf(path)
        if fs.children.get(a): raise OSError(_errno.ENOTEMPTY, os.strerror(_errno.ENOTEMPTY), os.fspath(path))
        fs.dirs.discard(a)
        fs.mtimes.pop(a, None)
        fs.canon.pop(a.lower(), None)
        fs.children.pop(a, None)
        ch = fs.children.get(os.path.dirname(a))
        if ch: ch.discard(os.path.basename(a))
    def v_remove(path, *a_, **k_):
        a = fs.abs_(path)
        if not fs.is_ram(a): return R['remove'](path, *a_, **k_)
        if a in fs.files: fs.drop_file(a)
        elif a in fs.dirs: raise IsADirectoryError(_errno.EISDIR, os.strerror(_errno.EISDIR), os.fspath(path))
        elif fs.kind(a) == 'ovl' and R['isfile'](a): R['remove'](path)
        else: raise nf(path)
    def _move_ram(sa, da):
        if sa in fs.files:
            fs.put(da, fs.files[sa])
            fs.drop_file(sa)
            return
        if sa in fs.dirs:
            fs.mkdirs(da)
            for n in list(fs.children.get(sa, ())): _move_ram(os.path.join(sa, n), os.path.join(da, n))
            v_rmdir(sa)
            return
        raise nf(sa)
    def v_rename(src, dst, *a_, **k_):
        sa, da = (fs.abs_(src), fs.abs_(dst))
        if not fs.is_ram(sa) and (not fs.is_ram(da)): return R['rename'](src, dst, *a_, **k_)
        if not fs.is_ram(sa):
            fs.put(da, fs.read_any(src))
            R['remove'](src)
            return
        if not fs.is_ram(da):
            fs.write_any(dst, fs.read_any(src))
            fs.drop_file(sa)
            return
        _move_ram(sa, da)
    def v_stat(path, *a_, **k_):
        if isinstance(path, (str, os.PathLike)):
            a = fs.abs_(path)
            if fs.is_ram(a) and (a in fs.files or a in fs.dirs): return fs.stat_result(a)
            if fs.kind(a) == 'iso': raise nf(path)
        return R['stat'](path, *a_, **k_)
    def v_lstat(path, *a_, **k_):
        if isinstance(path, (str, os.PathLike)):
            a = fs.abs_(path)
            if fs.is_ram(a) and (a in fs.files or a in fs.dirs): return fs.stat_result(a)
            if fs.kind(a) == 'iso': raise nf(path)
        return R['lstat'](path, *a_, **k_)
    os.listdir, os.scandir, os.walk = (v_listdir, v_scandir, v_walk)
    os.makedirs, os.mkdir, os.rmdir = (v_makedirs, v_mkdir, v_rmdir)
    os.remove = os.unlink = v_remove
    os.rename = os.replace = v_rename
    os.stat, os.lstat = (v_stat, v_lstat)
    def p_exists(path):
        try: a = fs.abs_(path)
        except TypeError: return R['exists'](path)
        return fs.exists(a) if fs.is_ram(a) else R['exists'](path)
    def p_isfile(path):
        try: a = fs.abs_(path)
        except TypeError: return R['isfile'](path)
        return fs.is_file(a) if fs.is_ram(a) else R['isfile'](path)
    def p_isdir(path):
        try: a = fs.abs_(path)
        except TypeError: return R['isdir'](path)
        return fs.is_dir(a) if fs.is_ram(a) else R['isdir'](path)
    def p_getsize(path):
        a = fs.abs_(path)
        if a in fs.files: return len(fs.files[a])
        if a in fs.dirs: return 4096
        if fs.kind(a) == 'iso': raise nf(path)
        return R['getsize'](path)
    def p_getmtime(path):
        a = fs.abs_(path)
        if a in fs.mtimes: return fs.mtimes[a]
        if fs.kind(a) == 'iso': raise nf(path)
        return R['getmtime'](path)
    os.path.exists = p_exists
    os.path.lexists = p_exists
    os.path.isfile, os.path.isdir = (p_isfile, p_isdir)
    os.path.getsize, os.path.getmtime = (p_getsize, p_getmtime)
    def _magic(s): return any((ch in s for ch in '*?['))
    def _vglob(pat):
        d, b = os.path.split(pat)
        dirs = [d] if not _magic(d) else _vglob(d)
        out = []
        for dd in dirs:
            if not _magic(b):
                cand = os.path.join(dd, b) if dd else b
                if p_exists(cand): out.append(cand)
                continue
            try: names = v_listdir(dd or '.')
            except OSError: continue
            for n in _fnm.filter(names, b):
                if n.startswith('.') and (not b.startswith('.')): continue
                out.append(os.path.join(dd, n) if dd else n)
        return out
    def v_glob(pathname, *a_, **k_):
        pat = os.fspath(pathname)
        prefix = re.split('[*?\\[]', pat, 1)[0]
        base = fs.abs_(os.path.dirname(prefix) or '.')
        if fs.kind(base) == 'real' or '**' in pat: return R['glob'](pathname, *a_, **k_)
        return _vglob(pat)
    glob.glob = v_glob
    def _dest(src, dst):
        da = fs.abs_(dst)
        if fs.is_dir(da) or os.fspath(dst).endswith(('/', os.sep)): return os.path.join(os.fspath(dst), os.path.basename(os.fspath(src).rstrip('/' + os.sep)))
        return os.fspath(dst)
    def v_copy2(src, dst, *a_, **k_):
        if not fs.is_ram(fs.abs_(src)) and (not fs.is_ram(fs.abs_(dst))): return R['copy2'](src, dst, *a_, **k_)
        d = _dest(src, dst)
        ui.editing(d, 'คัดลอก')
        fs.write_any(d, fs.read_any(src))
        return d
    def v_copyfile(src, dst, *a_, **k_):
        if not fs.is_ram(fs.abs_(src)) and (not fs.is_ram(fs.abs_(dst))): return R['copyfile'](src, dst, *a_, **k_)
        fs.write_any(dst, fs.read_any(src))
        return dst
    def v_copytree(src, dst, symlinks=False, ignore=None, copy_function=None, ignore_dangling_symlinks=False, dirs_exist_ok=False):
        if not fs.is_ram(fs.abs_(src)) and (not fs.is_ram(fs.abs_(dst))): return R['copytree'](src, dst, symlinks, ignore, copy_function or R['copy2'], ignore_dangling_symlinks, dirs_exist_ok)
        sa, da = (fs.abs_(src), fs.abs_(dst))
        if fs.is_dir(da) and (not dirs_exist_ok): raise FileExistsError(_errno.EEXIST, os.strerror(_errno.EEXIST), os.fspath(dst))
        if fs.is_ram(da): fs.mkdirs(da)
        for n in v_listdir(src):
            s, d = (os.path.join(os.fspath(src), n), os.path.join(os.fspath(dst), n))
            if ignore and n in ignore(os.fspath(src), [n]): continue
            if p_isdir(s): v_copytree(s, d, symlinks, ignore, copy_function, ignore_dangling_symlinks, True)
            else:
                ui.editing(d, 'คัดลอก')
                fs.write_any(d, fs.read_any(s))
        return dst
    def v_rmtree(path, ignore_errors=False, onerror=None, *a_, **k_):
        a = fs.abs_(path)
        if not fs.is_ram(a): return R['rmtree'](path, ignore_errors, onerror, *a_, **k_)
        if a not in fs.dirs and a not in fs.files:
            if ignore_errors: return
            raise nf(path)
        fs.drop_tree(a)
    def v_move(src, dst, copy_function=None):
        sa, da = (fs.abs_(src), fs.abs_(dst))
        if not fs.is_ram(sa) and (not fs.is_ram(da)): return R['move'](src, dst, copy_function or R['copy2'])
        d = _dest(src, dst)
        ui.editing(d, 'ย้าย')
        if p_isdir(src):
            v_copytree(src, d, dirs_exist_ok=True)
            v_rmtree(src)
        else:
            fs.write_any(d, fs.read_any(src))
            v_remove(src)
        return d
    shutil.copy2 = v_copy2
    shutil.copy = v_copy2
    shutil.copyfile = v_copyfile
    shutil.copytree, shutil.rmtree, shutil.move = (v_copytree, v_rmtree, v_move)
    def _pw(name, ram_impl):
        real_m = R['P.' + name]
        def m(self, *a_, **k_):
            if fs.is_ram(fs.abs_(self)): return ram_impl(self, *a_, **k_)
            return real_m(self, *a_, **k_)
        setattr(P, name, m)
    _pw('exists', lambda s: fs.exists(fs.abs_(s)))
    _pw('is_file', lambda s: fs.is_file(fs.abs_(s)))
    _pw('is_dir', lambda s: fs.is_dir(fs.abs_(s)))
    _pw('read_bytes', lambda s: fs.read_any(s))
    _pw('write_bytes', lambda s, data: (ui.editing(str(s), 'แก้ไข'), fs.put(fs.abs_(s), bytes(memoryview(data))), len(data))[-1])
    _pw('read_text', lambda s, encoding=None, errors=None: fs.read_any(s).decode(encoding or _locale.getpreferredencoding(False), errors or 'strict'))
    _pw('write_text', lambda s, data, encoding=None, errors=None, newline=None: (ui.editing(str(s), 'แก้ไข'), fs.put(fs.abs_(s), data.encode(encoding or _locale.getpreferredencoding(False), errors or 'strict')), len(data))[-1])
    def _unlink(s, missing_ok=False):
        try: v_remove(s)
        except FileNotFoundError:
            if not missing_ok: raise
    _pw('unlink', _unlink)
    def _pmkdir(s, mode=511, parents=False, exist_ok=False):
        a = fs.abs_(s)
        if fs.is_dir(a):
            if exist_ok: return
            raise FileExistsError(_errno.EEXIST, os.strerror(_errno.EEXIST), str(s))
        if not parents and (not fs.is_dir(os.path.dirname(a))): raise nf(os.path.dirname(a))
        fs.mkdirs(a)
    _pw('mkdir', _pmkdir)
    _pw('iterdir', lambda s: (s / n for n in v_listdir(s)))
    _pw('rename', lambda s, t: (v_rename(s, t), P(t))[-1])
    _pw('stat', lambda s, **k: v_stat(s))
    _pw('open', lambda s, mode='r', buffering=-1, encoding=None, errors=None, newline=None: vopen(s, mode, buffering, encoding, errors, newline))
    _pw('touch', lambda s, mode=438, exist_ok=True: None if fs.exists(fs.abs_(s)) else fs.put(fs.abs_(s), b''))
    globals().update(listdir=os.listdir, remove=os.remove)
    return fs
_RAMFS = _install_ramfs()
def show_logo(): pass
_Z_TRACK = {}
_Z_ASSET = set()

def k_task_skins():
    skins = []
    try:
        for f in sorted(os.listdir(K_TASKS_DIR)):
            stem, ext = os.path.splitext(f)
            if ext.lower() == '.jpg' and stem.isdigit() and (int(stem) not in skins): skins.append(int(stem))
    except Exception: pass
    return skins

def k_readable_text(data):
    head = data[:200]
    if b'\x00' in head or data[:4] == K_ZHEAD or data[:4] == K_ZMAGIC: return False
    try: t = data.decode('utf-8-sig')
    except UnicodeDecodeError:
        try: t = data.decode('iso-8859-1')
        except Exception: return False
    return t.lstrip().startswith('<')

def k_binary_tree_ok(data):
    if len(data) < 16 or int.from_bytes(data[:4], 'little') != len(data): return False
    try:
        bp = BinaryParser(BytesIO(data))
        bp.parse()
        tag = bp.root.tag
        return bool(tag) and tag.replace('_', '').replace('.', '').isalnum()
    except Exception: return False

def k_track_key(path):
    parts = os.path.normpath(path).split(os.sep)
    if 'CommonActions' in parts: return 'CA|' + '/'.join(parts[parts.index('CommonActions') + 1:]).lower()
    return 'HERO|' + '/'.join(parts[-3:]).lower()

def k_open_for_edit(path, allow_binary=False):
    try:
        with open(path, 'rb') as f: data = f.read()
    except Exception: return False
    flags = set()
    original = data
    if not k_readable_text(data):
        dec = k_decompress(data)
        if dec is not None:
            data = dec
            flags.add('zstd')
        if allow_binary and (not k_readable_text(data)) and k_binary_tree_ok(data):
            data = bytes_to_xml(data)
            flags.add('bin')
    if flags:
        with open(path, 'wb') as f: f.write(data)
        _Z_TRACK[k_track_key(path)] = flags
        _Z_ORIG[k_track_key(path)] = (original, data)
        ui.editing(path, 'คลายบีบอัด' if 'zstd' in flags else 'bytes→xml', force=True)
        return True
    return False

def k_restore(path):
    flags = _Z_TRACK.get(k_track_key(path))
    if not flags or not os.path.isfile(path): return False
    with open(path, 'rb') as f: data = f.read()
    saved = _Z_ORIG.pop(k_track_key(path), None)
    if saved is not None and saved[1] == data: data = saved[0]
    else:
        if 'bin' in flags: data = xml_to_bytes(data)
        if 'zstd' in flags:
            if path.lower().endswith('.xml') and (not data.startswith(K_BOM)): data = K_BOM + data
            data = k_compress_ages(data)
    with open(path, 'wb') as f: f.write(data)
    ui.editing(path, 'บีบอัด zstd', force=True)
    del _Z_TRACK[k_track_key(path)]
    return True
K_ZIP_ORDER = ('imprint', 'skill', 'Stone')

def k_pack_entry(path):
    with open(path, 'rb') as f: data = f.read()
    if data[:2] == b'"J': return data
    if path.lower().endswith('.xml') and k_readable_text(data):
        if not data.startswith(K_BOM): data = K_BOM + data
        return k_compress_ages(data)
    return data

def k_zip_info(name):
    zi = zipfile.ZipInfo(name, (1980, 1, 1, 0, 0, 0))
    zi.compress_type = zipfile.ZIP_STORED
    zi.create_system = 0
    zi.create_version = 51
    zi.extract_version = 10
    zi.external_attr = 0
    return zi

def k_pack_actions(hero_dir, hero_name, zip_path):
    subs = [d for d in K_ZIP_ORDER if os.path.isdir(os.path.join(hero_dir, d))]
    subs += sorted((d for d in os.listdir(hero_dir) if os.path.isdir(os.path.join(hero_dir, d)) and d not in subs))
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_STORED) as zf:
        for sub in subs:
            base = os.path.join(hero_dir, sub)
            for fn in sorted(os.listdir(base), key=lambda x: x.lower()):
                fp = os.path.join(base, fn)
                if os.path.isfile(fp):
                    zi = k_zip_info(hero_name + '/' + sub + '/' + fn)
                    with zf.open(zi, 'w') as dest: dest.write(k_pack_entry(fp))
                    zi.external_attr = 0

def k_find_ci(base, rel):
    cur = base
    for part in rel.split('/'):
        if not os.path.isdir(cur): return None
        hit = next((n for n in os.listdir(cur) if n.lower() == part.lower()), None)
        if hit is None: return None
        cur = os.path.join(cur, hit)
    return cur if os.path.isfile(cur) else None

def k_zero_skin_ids(path, skins):
    with open(path, 'rb') as f: data = f.read()
    new, hit = (data, 0)
    for s in skins:
        z = s // 100 * 100
        if z == s: continue
        pat = re.compile(b'(?<![0-9A-Za-z])' + str(s).encode() + b'(?![0-9A-Za-z])')
        new, n = pat.subn(str(z).encode(), new)
        hit += n
    if hit:
        with open(path, 'wb') as f: f.write(new)
        ui.editing(path, f'แก้เลขสกิน ({hit} จุด)', force=True)
    return hit

def step_ca_prepare():
    skins = k_task_skins()
    for rel in KB_CA_NEEDED:
        p = k_find_ci(K_CA_DIR, rel)
        if not p:
            ui.warn('ไม่พบไฟล์ใน CommonActions (ข้าม)', os.path.join(K_CA_DIR, rel))
            continue
        k_open_for_edit(p)
        if rel in KB_CA_SPECIAL: k_zero_skin_ids(p, skins)

def step_ca_compress():
    for rel in KB_CA_NEEDED:
        p = k_find_ci(K_CA_DIR, rel)
        if p: k_restore(p)

def step_assetrefs_decompress():
    d = os.path.join('AssetRefs', 'Hero')
    if not os.path.isdir(d): return
    for f in sorted(os.listdir(d)):
        if not f.endswith('.bytes'): continue
        p = os.path.join(d, f)
        with open(p, 'rb') as fh: data = fh.read()
        if k_binary_tree_ok(data) or k_readable_text(data): continue
        dec = k_decompress(data)
        if dec is not None:
            with open(p, 'wb') as fh: fh.write(dec)
            _Z_ASSET.add(f)
            ui.editing(p, 'คลายบีบอัด', force=True)

def step_assetrefs_recompress():
    d = os.path.join('AssetRefs', 'Hero')
    if not os.path.isdir(d): return
    for f in sorted(os.listdir(d)):
        if f in _Z_ASSET:
            p = os.path.join(d, f)
            with open(p, 'rb') as fh: data = fh.read()
            if not data.startswith(K_ZHEAD):
                with open(p, 'wb') as fh: fh.write(k_compress(data))
                ui.editing(p, 'บีบอัด zstd', force=True)

def k_hero_dirs():
    prefixes = {str(s)[:3] for s in k_task_skins()}
    found = []
    for name in heroes:
        if name.split('_', 1)[0] in prefixes and os.path.isdir(name): found.append(name)
    return found

def step_skill_prepare():
    for hero in k_hero_dirs():
        sd = os.path.join(hero, 'skill')
        if not os.path.isdir(sd): continue
        for f in sorted(os.listdir(sd)):
            low = f.lower()
            if low.endswith('.xml'): k_open_for_edit(os.path.join(sd, f))
            elif low.endswith('.bytes'): k_open_for_edit(os.path.join(sd, f), allow_binary=True)

def step_skill_recompress():
    roots = ['.', os.path.join('Ages', 'Prefab_Characters', 'Prefab_Hero')]
    for base in roots:
        for hero in k_hero_dirs() if base == '.' else [n for n in os.listdir(base) if os.path.isdir(os.path.join(base, n))] if os.path.isdir(base) else []:
            sd = os.path.join(base, hero, 'skill')
            if not os.path.isdir(sd): continue
            for f in sorted(os.listdir(sd)): k_restore(os.path.join(sd, f))

def k_organ_patch(binary_data, skins):
    for s in skins:
        z = s // 100 * 100
        if z != s: binary_data = binary_data.replace(struct.pack('<H', s), struct.pack('<H', z))
    return binary_data

def k_prune_unmodified():
    organ = os.path.join('Databin', 'Client', 'Actor', 'organSkin.bytes')
    if _ORGAN_EDITED is False and os.path.isfile(organ):
        os.remove(organ)
        _DB_Z.pop(os.path.normpath(organ), None)
        ui.info('ไม่มีการแก้ไข → ลบออกก่อนบีบอัด', organ)
    elif _ORGAN_EDITED: ui.info('organSkin.bytes มีส่วนแก้ไข → เก็บไว้', organ)
    senior = os.path.join('Databin', 'Client', 'Actor', 'ResSkinSeniorLabelCfg.bytes')
    if _SENIOR_EDITED is not True and os.path.isfile(senior):
        os.remove(senior)
        _DB_Z.pop(os.path.normpath(senior), None)
        ui.info('ResSkinSeniorLabelCfg.bytes ไม่มีการแก้ไข → ลบออกก่อนบีบอัด', senior)
    elif _SENIOR_EDITED: ui.info('ResSkinSeniorLabelCfg.bytes มีส่วนแก้ไข → เก็บไว้', senior)
    if _THANOS_CHECKED:
        for fn in ('HeroSkin_1', 'HeroSkin_2'):
            p = os.path.join('Thanos', fn + '.bytes')
            if not os.path.isfile(p): continue
            if fn in _THANOS_EDITED: ui.info('Thanos มีส่วนแก้ไข → เก็บไว้', p)
            else:
                os.remove(p)
                ui.info('Thanos ไม่มีการแก้ไข → ลบออกก่อนบีบอัด', p)
        if os.path.isdir('Thanos') and (not os.listdir('Thanos')): os.rmdir('Thanos')
K_EXTRA_DIR = os.path.join('.EXTRA', '.SCRIPT')

def k_extra_is_compressed(data):
    if data[:4] == K_ZHEAD: return True
    if data.find(K_ZMAGIC, 0, 32) >= 0 and k_decompress(data) is not None: return True
    return False
def k_extra_is_readable(data): return k_readable_text(data) or k_binary_tree_ok(data)

def k_extra_prepare(name, data):
    if k_extra_is_compressed(data): return (data, 'บีบอัดอยู่แล้ว (ใช้ตามเดิม)')
    if k_extra_is_readable(data):
        if name.lower().endswith('.xml') and (not data.startswith(K_BOM)): data = K_BOM + data
        return (k_compress_ages(data), 'บีบอัด zstd')
    return (data, 'อ่านไม่ได้ (ไม่บีบอัด)')

def k_extra_zips(skin):
    s = str(skin)
    cands = [s] + ([s[:5]] if len(s) > 5 else [])
    for sid in cands:
        d = os.path.join(K_EXTRA_DIR, sid[:3], sid)
        if os.path.isdir(d):
            zs = [os.path.join(d, f) for f in sorted(os.listdir(d)) if f.lower().endswith('.zip')]
            if zs: return zs
    return []

def k_extra_safe_rel(name):
    rel = name.replace('\\', '/').lstrip('/')
    parts = [p for p in rel.split('/') if p not in ('', '.')]
    if not parts or '..' in parts or ':' in parts[0]: return None
    return parts
_EXTRA_CACHE = None
_EXTRA_USED = set()
K_EXTRA_HERO_RE = re.compile('^\\d{3}_')

def k_extra_entries():
    global _EXTRA_CACHE
    if _EXTRA_CACHE is not None: return _EXTRA_CACHE
    entries = {}
    for skin in k_task_skins():
        zips = k_extra_zips(skin)
        if not zips: ui.info('ไม่พบ EXTRA ของสกินนี้ (ข้าม)', os.path.abspath(os.path.join(K_EXTRA_DIR, str(skin)[:3], str(skin))))
        for zp in zips:
            ui.editing(zp, 'แตกไฟล์ EXTRA', force=True)
            try: zf = zipfile.ZipFile(zp, 'r')
            except zipfile.BadZipFile:
                ui.warn('ไฟล์ ZIP เสีย (ข้าม)', zp)
                continue
            with zf:
                infos = [i for i in zf.infolist() if not i.is_dir()]
                rels = [(i, k_extra_safe_rel(i.filename)) for i in infos]
                rels = [(i, r) for i, r in rels if r]
                stem = os.path.splitext(os.path.basename(zp))[0]
                firsts = {r[0] for _, r in rels}
                strip = len(firsts) == 1 and all((len(r) > 1 for _, r in rels)) and (next(iter(firsts)) not in K_OUT_FOLDERS) and (next(iter(firsts)) in (stem, str(skin)))
                for info, parts in rels:
                    if strip: parts = parts[1:]
                    arc = '/'.join(parts)
                    data, how = k_extra_prepare(arc, zf.read(info))
                    entries[arc] = (data, how)
    _EXTRA_CACHE = entries
    return entries

def step_extra_actions():
    base = os.path.join('Ages', 'Prefab_Characters', 'Prefab_Hero')
    done = 0
    for arc, (data, how) in k_extra_entries().items():
        parts = arc.split('/')
        if len(parts) < 2 or not K_EXTRA_HERO_RE.match(parts[0]): continue
        hero = parts[0]
        hero_dir = os.path.join(base, hero)
        if not os.path.isdir(hero_dir):
            hit = next((n for n in (os.listdir(base) if os.path.isdir(base) else []) if n.lower() == hero.lower()), None)
            if hit is None:
                ui.warn('ไม่พบโฟลเดอร์ฮีโร่ที่แตกจาก Actions (ข้าม EXTRA)', hero_dir)
                _EXTRA_USED.add(arc)
                continue
            hero_dir = os.path.join(base, hit)
        dst = os.path.join(hero_dir, *parts[1:])
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(dst, 'wb') as fh: fh.write(data)
        _EXTRA_USED.add(arc)
        done += 1
        ui.editing(dst, 'วางทับ (EXTRA) · ' + how, force=True)
    return done

def step_extra_overlay():
    out = {}
    for arc, (data, how) in k_extra_entries().items():
        if arc in _EXTRA_USED: continue
        out[arc] = data
        ui.editing(arc, 'วางทับ (EXTRA) · ' + how, force=True)
    return out
K_LOG_FILE = 'list_skins.log'
K_HEROSKIN_PATH = os.path.join('Resources', 'Databin', 'Client', 'Actor', 'heroSkin.bytes')
K_LANG_DIR = os.path.join('Resources', 'Languages', 'TH_Garena_TH')

def k_read_plain(path):
    with open(path, 'rb') as f: data = f.read()
    pos = data.find(b'(\xb5/\xfd', 0, 16)
    if pos < 0: return data
    return get_decompressor().decompressobj().decompress(data[pos:])

def k_skin_records():
    d = k_read_plain(K_HEROSKIN_PATH)
    if d[:4] != b'MSES': return {}
    records = {}
    pos = struct.unpack_from('<I', d, 132)[0]
    for _ in range(struct.unpack_from('<I', d, 12)[0]):
        size = struct.unpack_from('<I', d, pos)[0]
        body = d[pos + 4:pos + 4 + size]
        pos += 4 + size
        texts = []
        i = 8
        while i + 5 <= len(body) and len(texts) < 2:
            n = struct.unpack_from('<I', body, i)[0]
            if 2 <= n <= 2048 and i + 4 + n <= len(body) and (body[i + 3 + n] == 0):
                try:
                    texts.append(body[i + 4:i + 3 + n].decode('utf-8'))
                    i += 4 + n
                    continue
                except UnicodeDecodeError: pass
            i += 1
        records[struct.unpack_from('<I', body, 0)[0]] = texts
    return records

def k_language_table():
    table = {}
    for fn in sorted(os.listdir(K_LANG_DIR)):
        if not fn.lower().endswith('.txt'): continue
        text = k_read_plain(os.path.join(K_LANG_DIR, fn)).decode('utf-8-sig', 'replace')
        for line in text.splitlines():
            m = re.search('[=\\t]', line)
            if m and line[:m.start()].strip(): table.setdefault(line[:m.start()].strip(), line[m.end():].strip())
    return table

def k_language_names(skins):
    if not os.path.isdir(K_LANG_DIR): return {}
    try:
        records = k_skin_records()
        table = k_language_table()
    except Exception as e:
        ui.warn('อ่านชื่อจาก Languages ไม่ได้', str(e))
        return {}
    names = {}
    for skin in skins:
        hero = records.get(skin // 100 * 100, [])
        info = records.get(skin, [])
        hero_name = table.get(hero[0]) if hero else None
        skin_name = table.get(info[1]) if len(info) > 1 else None
        if hero_name and skin_name:
            full = re.sub('[\\\\/:*?"<>|\\x00-\\x1f]', '', hero_name + ' ' + skin_name)
            names[skin] = full.strip().rstrip('.')
    return names

def k_save_skin_list(skins, names):
    lines = []
    for i, skin in enumerate(skins, 1):
        label = names.get(skin)
        if not label:
            prefix = str(skin)[:3] + '_'
            folder = next((h for h in heroes if h.startswith(prefix)), '')
            label = '%s (%d)' % (folder, skin) if folder else str(skin)
        lines.append('%d. %s\n' % (i, label))
    with open(K_LOG_FILE, 'w', encoding='utf-8') as f: f.writelines(lines)

def k_finalize():
    ui.stage('บีบอัดผลงานเป็น ZIP')
    k_prune_unmodified()
    databin_restore_all()
    extra = step_extra_overlay()
    skins = k_task_skins()
    folders = [d for d in K_OUT_FOLDERS if os.path.isdir(d)]
    if 'assetbundle' in folders and (not any((fs_ for _r, _d, fs_ in os.walk('assetbundle')))):
        shutil.rmtree('assetbundle', ignore_errors=True)
        folders.remove('assetbundle')
    if not folders and (not extra):
        ui.warn('ไม่พบโฟลเดอร์ผลลัพธ์ให้บีบอัด', os.getcwd())
        return None
    names = k_language_names(skins)
    if skins: k_save_skin_list(skins, names)
    name = f'{names.get(skins[0], skins[0])}.zip' if len(skins) == 1 else f'Mod_{len(skins)}_Skin(s).zip'
    os.makedirs(K_ZIP_DIR, exist_ok=True)
    name = os.path.join(K_ZIP_DIR, name)
    if os.path.exists(name): os.remove(name)
    out = {}
    for d in folders:
        for r, _, fs in os.walk(d):
            for fn in sorted(fs):
                full = os.path.join(r, fn)
                arc = os.path.relpath(full, '.').replace(os.sep, '/')
                with open(full, 'rb') as fh: out[arc] = fh.read()
    low = {k.lower(): k for k in out}
    for arc, data in extra.items():
        old_arc = low.pop(arc.lower(), None)
        if old_arc is not None: out.pop(old_arc, None)
        out[arc] = data
        low[arc.lower()] = arc
    buf = BytesIO()
    with zipfile.ZipFile(buf, 'w', compression=zipfile.ZIP_DEFLATED) as zf:
        for arc, data in out.items():
            zf.writestr(arc, data)
            ui.editing(arc, 'บีบอัด')
    with open(name, 'wb') as fz: fz.write(buf.getvalue())
    buf.close()
    for d in folders: shutil.rmtree(d, ignore_errors=True)
    ui.finish(name)
    return name
SPECIAL_COMPONENT_SKINS = {'11620': {'สีม่วง': '1162001', 'สีเขียว': '1162002'}, '13311': None, '16707': None, '52007': {'สีฟ้า': '5200401', 'สีส้ม': '5200402'}}
SPECIAL_AW_SKINS = {'11620': {'สีม่วง': '<Item Var="String" Type="System.String">Prefab_Characters/Prefab_Hero/116_JingKe/component/11621_JingKe_RT_2', 'สีเขียว': '<Item Var="String" Type="System.String">Prefab_Characters/Prefab_Hero/116_JingKe/component/11621_JingKe_RT_3'}, '52007': {'ฟ้า': '<Item Var="String" Type="System.String">Prefab_Characters/Prefab_Hero/520_Veres/component/5208_Veres_RT_2', 'ส้ม': '<Item Var="String" Type="System.String">Prefab_Characters/Prefab_Hero/520_Veres/component/5208_Veres_RT_3'}, '54504': {'ชมพู่': '<Item Var="String" Type="System.String">Prefab_Characters/Prefab_Hero/545_Aim/component/5455_Aim_RT_2', 'เขียว': '<Item Var="String" Type="System.String">Prefab_Characters/Prefab_Hero/545_Aim/component/5455_Aim_RT_3'}}
selected_aw_paths = {}
_SKIN_CHOICES: dict = {}

def k_special_options(base_id):
    comp = SPECIAL_COMPONENT_SKINS.get(base_id)
    if isinstance(comp, dict) and comp: return list(comp.keys())
    aw = SPECIAL_AW_SKINS.get(base_id)
    if isinstance(aw, dict) and aw: return list(aw.keys())
    return []

def k_special_bases():
    out = []
    try:
        for f in sorted(os.listdir(K_TASKS_DIR)):
            stem, ext = os.path.splitext(f)
            if ext.lower() in ('.jpg', '.jpeg', '.png', '.webp') and stem.isdigit() and (len(stem) >= 5):
                b = stem[:5]
                if b not in out and k_special_options(b): out.append(b)
    except Exception: pass
    return out

def k_hero_label(base_id):
    hid = base_id[:3]
    for h in heroes:
        if h.startswith(hid + '_'): return h.split('_', 1)[1]
    return ''

def k_ask_special(base_id, idx=1, total=1):
    opts = k_special_options(base_id)
    if not opts:
        _SKIN_CHOICES[base_id] = ''
        return ''
    hero = k_hero_label(base_id)
    err = ''
    while True:
        ui.select_panel(base_id, hero, opts, idx, total, err)
        try: sel = input(ui.prompt()).strip()
        except EOFError: sel = ''
        if sel in ('', '0'):
            chosen, label = ('', 'ข้าม')
            break
        if sel.isdigit() and 1 <= int(sel) <= len(opts):
            chosen, label = (str(int(sel)), opts[int(sel) - 1])
            break
        err = f"ไม่มีตัวเลือก '{sel}' — พิมพ์ 1-{len(opts)} หรือกด Enter เพื่อข้าม"
    _SKIN_CHOICES[base_id] = chosen
    ui.select_done(label)
    return chosen

def k_select_mode():
    bases = k_special_bases()
    for n, b in enumerate(bases, 1):
        if b not in _SKIN_CHOICES: k_ask_special(b, n, len(bases))
    return bases

def k_ask_cover_mode():
    global _COVER_MODE
    err = ''
    while True:
        ui.panel('โหมดภาพในล็อบบี้  L O B B Y', [('1', ui.OPT[0], 'ภาพเคลื่อนไหวในล็อบบี้', 'สลับเลข 10620 ↔ 10600 ใน heroSkin.bytes'), ('2', ui.OPT[1], 'ภาพไม่เคลื่อนไหวในล็อบบี้', 'ไม่แก้ heroSkin.bytes เพิ่ม')], err=err)
        try: sel = input(ui.prompt('เลือก')).strip()
        except EOFError: sel = '2'
        if sel in ('1', '2'):
            _COVER_MODE = sel
            ui.select_done('ภาพเคลื่อนไหวในล็อบบี้' if sel == '1' else 'ภาพไม่เคลื่อนไหวในล็อบบี้')
            return sel
        err = f"ไม่มีตัวเลือก '{sel}' — พิมพ์ 1 หรือ 2"

def k_boot():
    k_select_mode()
    k_ask_cover_mode()
    if ui.tty: ui.clear()
    ui.intro()
    for _m in _INSTALLED_NOW: ui.info(f'Install Module: {_m} ✔')
    for _m in _INSTALL_FAILED: ui.warn(f'Install Module: {_m} ไม่สำเร็จ (ใช้โหมดสำรอง)')
    print()
k_boot()
images_dir = 'Tasks'
destination_root = '.'
image_ids = {os.path.splitext(f)[0][:3] for f in os.listdir(images_dir) if f.endswith('.jpg')}
ui.stage('คัดลอก Actions + CommonActions')
hero_actions_dir = 'Resources/Ages/Prefab_Characters/Prefab_Hero'
for filename in os.listdir(hero_actions_dir):
    src = os.path.join(hero_actions_dir, filename)
    if filename == 'CommonActions.pkg.bytes':
        relative_path = os.path.relpath(src, 'Resources')
        dst = os.path.join(destination_root, relative_path)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(src, dst)
        print
    elif filename.startswith('Actor_') and filename.endswith('_Actions.pkg.bytes'):
        hero_id = filename.split('_')[1]
        if hero_id[:3] in image_ids:
            relative_path = os.path.relpath(src, 'Resources')
            dst = os.path.join(destination_root, relative_path)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(src, dst)
            print
ui.stage('คัดลอก AssetRefs')
assetref_dir = 'Resources/AssetRefs/Hero'
for filename in os.listdir(assetref_dir):
    if filename.endswith('_AssetRef.bytes'):
        hero_id = filename.split('_')[0]
        if hero_id[:3] in image_ids:
            src = os.path.join(assetref_dir, filename)
            relative_path = os.path.relpath(src, 'Resources')
            dst = os.path.join(destination_root, relative_path)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(src, dst)
            print
ui.stage('คัดลอก Databin')
databin_files = ['Actor/heroSkin.bytes', 'Actor/organSkin.bytes', 'Actor/ResSkinSeniorLabelCfg.bytes', 'Character/ResCharacterComponent.bytes', 'Motion/ResSkinMotionBaseCfg.bytes', 'Huanhua/ResSkinExclusiveBattleEffectCfg.bytes', 'Huanhua/ResBillboardCfg.bytes', 'Huanhua/ResKillBillboardCfg.bytes', 'Huanhua/ResBillboardSkinCfg.bytes', 'Skill/liteBulletCfg.bytes', 'Skill/skillmark.bytes', 'Shop/HeroSkinShop.bytes', 'Sound/BattleBank.bytes', 'Sound/ChatSound.bytes', 'Sound/HeroSound.bytes', 'Sound/LobbyBank.bytes', 'Sound/LobbySound.bytes']
databin_root = 'Resources/Databin/Client'
for relative_path in databin_files:
    src = os.path.join(databin_root, relative_path)
    relative_path_out = os.path.relpath(src, 'Resources')
    dst = os.path.join(destination_root, relative_path_out)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if os.path.exists(src):
        shutil.copy2(src, dst)
        print
    else: print
ui.stage('Databin : คลายบีบอัดทั้งหมด (zstd dict)')
databin_prepare()
ui.stage('คัดลอก Infos / Languages / AssetBundle')
infos_dir = 'Resources/Prefab_Characters'
for filename in os.listdir(infos_dir):
    if filename.startswith('Actor_') and filename.endswith('_Infos.pkg.bytes'):
        hero_id = filename.split('_')[1]
        if hero_id[:3] in image_ids:
            src = os.path.join(infos_dir, filename)
            relative_path = os.path.relpath(src, 'Resources')
            dst = os.path.join(destination_root, relative_path)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(src, dst)
            print
languages_dir = 'Resources/Languages/TH_Garena_TH'
if os.path.exists(languages_dir):
    dst_languages = os.path.join(destination_root, os.path.relpath(languages_dir, 'Resources'))
    if os.path.isdir(languages_dir):
        shutil.copytree(languages_dir, dst_languages, dirs_exist_ok=True)
        print
    else:
        shutil.copy2(languages_dir, dst_languages)
        print
else: print
assetbundle_dir = 'Resources/assetbundle'
assetbundle_file = 'Resources/resourceverificationinfosetall.assetbundle'
if os.path.exists(assetbundle_dir):
    dst_assetbundle = os.path.join(destination_root, os.path.relpath(assetbundle_dir, 'Resources'))
    shutil.copytree(assetbundle_dir, dst_assetbundle, dirs_exist_ok=True)
    print
else: print
if os.path.exists(assetbundle_file):
    dst_file = os.path.join(destination_root, os.path.relpath(assetbundle_file, 'Resources'))
    os.makedirs(os.path.dirname(dst_file), exist_ok=True)
    shutil.copy2(assetbundle_file, dst_file)
    print
else: print
print
AOV_TH_FILES = {'16707': ('assetbundle/battle/skin/1678_sunwukong_aw1_battle.assetbundle', 'assetbundle/battle/skin/1678_sunwukong_aw1_battle_low_raw_h.assetbundle')}
for _sid in sorted({str(_s)[:5] for _s in k_task_skins() if len(str(_s)) >= 5}):
    for _rel in AOV_TH_FILES.get(_sid, ()):
        _src = os.path.join('AOV_TH', _sid, _rel)
        if not os.path.isfile(_src): continue
        _dst = os.path.join('.', _rel)
        os.makedirs(os.path.dirname(_dst), exist_ok=True)
        shutil.copy2(_src, _dst)
if os.path.isdir(os.path.join('Resources', 'Thanos')):
    for _f in ['Thanos/HeroSkin_1.bytes', 'Thanos/HeroSkin_2.bytes']:
        _src = os.path.join('Resources', _f)
        _dst = os.path.join('.', _f)
        if os.path.isfile(_src):
            os.makedirs(os.path.dirname(_dst), exist_ok=True)
            shutil.copy2(_src, _dst)
target_path = '.'

def process_folder(folder_path):
    if not os.path.exists(folder_path):
        print
        return
    for subfolder in os.listdir(folder_path):
        subfolder_path = os.path.join(folder_path, subfolder)
        if os.path.isdir(subfolder_path):
            if subfolder == 'Ages': process_ages(subfolder_path)
            elif subfolder == 'Prefab_Characters': process_prefab_characters(subfolder_path)
            elif subfolder == 'Prefab_Hero': process_prefab_hero(subfolder_path)
            elif subfolder == 'AssetRefs': process_assetrefs(subfolder_path)

def safe_delete(path):
    try:
        if os.path.isdir(path):
            shutil.rmtree(path)
            print
        elif os.path.isfile(path):
            os.remove(path)
            print
    except Exception as e: print

def process_ages(ages_path):
    for subfolder in os.listdir(ages_path):
        subfolder_path = os.path.join(ages_path, subfolder)
        if subfolder == 'CommonActions': continue
        if os.path.isdir(subfolder_path) and subfolder == 'Prefab_Characters':
            for prefab_subfolder in os.listdir(subfolder_path):
                prefab_subfolder_path = os.path.join(subfolder_path, prefab_subfolder)
                if prefab_subfolder == 'Prefab_Hero': process_prefab_hero(prefab_subfolder_path)
                else: safe_delete(prefab_subfolder_path)
        else: safe_delete(subfolder_path)

def process_prefab_hero(prefab_hero_path):
    files_to_delete = ['NewbieActions.pkg.bytes', 'Actor_808_Actions.pkg.bytes', 'Actor_175_RapidActions.pkg.bytes', 'Actor_174_RapidActions.pkg.bytes', 'Actor_127_RapidActions.pkg.bytes', 'Actor_109_RapidActions.pkg.bytes', 'Actor_108_RapidActions.pkg.bytes']
    for file in os.listdir(prefab_hero_path):
        file_path = os.path.join(prefab_hero_path, file)
        if file in files_to_delete: safe_delete(file_path)
        elif file == 'CommonActions.pkg.bytes':
            target_destination = os.path.join(target_path, 'Ages/CommonActions.pkg.bytes')
            shutil.move(file_path, target_destination)
            print
            target_folder = os.path.join(target_path, 'Ages/CommonActions')
            try:
                with zipfile.ZipFile(target_destination, 'r') as zip_ref:
                    zip_ref.extractall(target_folder)
                    print
                safe_delete(target_destination)
            except zipfile.BadZipFile: print

def process_prefab_characters(prefab_characters_path):
    files_to_delete = ['Actor_808_Infos.pkg.bytes', 'Actor_809_Infos.pkg.bytes', 'Actor_999_Infos.pkg.bytes', 'Prefab_Monster.pkg.bytes', 'Prefab_Organ.pkg.bytes', 'Prefab_Soldier.pkg.bytes']
    for file in os.listdir(prefab_characters_path):
        file_path = os.path.join(prefab_characters_path, file)
        if file in files_to_delete: safe_delete(file_path)

def process_assetrefs(assetrefs_path):
    for file in os.listdir(assetrefs_path):
        file_path = os.path.join(assetrefs_path, file)
        if os.path.isdir(file_path) and file == 'Hero':
            print
            continue
        safe_delete(file_path)

def write_bbr_to_file(file_path):
    with open(file_path, 'wb') as file:
        file.write(b'')
        print
ui.stage('จัดโฟลเดอร์ + แตก CommonActions')
process_folder(target_path)
ui.stage('เช็ค/คลายบีบอัด CommonActions (KB_CA_NEEDED)')
step_ca_prepare()
ui.stage('AssetRefs : bytes → xml')
step_assetrefs_decompress()
for file in os.listdir('AssetRefs/Hero'):
    if not file.endswith('.bytes'): continue
    path = os.path.join('AssetRefs/Hero', file)
    try:
        with open(path, 'rb') as f: data = f.read()
        if not k_readable_text(data): data = bytes_to_xml(data)
        with open(path.replace('.bytes', '.xml'), 'wb') as f: f.write(data)
    except Exception as e:
        ui.warn(f'แปลง bytes→xml ไม่ได้ ({e})', path)
        os.remove(path)
folder = 'AssetRefs/Hero'
for filename in os.listdir(folder):
    if not filename.lower().endswith(('.xml', '.bytes')): continue
    filepath = os.path.join(folder, filename)
    try:
        tree = ET.parse(filepath)
        root = tree.getroot()
        tags_with_items = [tag for tag in root.iter() if tag.findall('Item')]
        tag_groups = {}
        for tag in tags_with_items:
            key = (tag.tag, tag.attrib.get('Var', ''))
            tag_groups.setdefault(key, []).append(tag)
        for group in tag_groups.values():
            if len(group) >= 2:
                top_tag = group[0]
                for bottom_tag in group[1:]:
                    for item in bottom_tag.findall('Item'): top_tag.append(copy.deepcopy(item))
        tree.write(filepath, encoding='utf-8', xml_declaration=True)
        print
    except Exception as e: print

def update_skin_data_in_py_files(directory):
    for root, _, files in os.walk(directory):
        for filename in files:
            if filename.endswith('.xml'):
                base = os.path.splitext(filename)[0]
                new_name = base + '.bytes'
                old_path = os.path.join(root, filename)
                new_path = os.path.join(root, new_name)
                os.rename(old_path, new_path)
                print
directory = './AssetRefs/Hero'
update_skin_data_in_py_files(directory)
DevicePath = os.getcwd()
ActorActions_folder = os.path.join(DevicePath, 'Ages', 'Prefab_Characters', 'Prefab_Hero')
task_folder = 'Tasks'
files = os.listdir(task_folder)
extracted_folders = []
for jpg_file in files:
    num = jpg_file[:3]
    zip_file = os.path.join('Ages', 'Prefab_Characters', 'Prefab_Hero', f'Actor_{num}_Actions.pkg.bytes')
    if os.path.exists(zip_file):
        zip_dir = os.path.dirname(zip_file)
        with zipfile.ZipFile(zip_file, 'r') as zip_ref:
            zip_ref.extractall(zip_dir)
            top_folder = zip_ref.namelist()[0].split('/')[0]
            if top_folder not in extracted_folders: extracted_folders.append(top_folder)
    else: print
task_folder = 'Tasks'
assetrefs_folder = os.path.join('AssetRefs', 'Hero')
heroes_folder = os.path.join('Ages', 'Prefab_Characters', 'Prefab_Hero')
for filename in os.listdir(task_folder):
    id = filename[:3]
    binary_filepath = glob.glob(f'{assetrefs_folder}/{id}_AssetRef.bytes')
    if binary_filepath:
        hero_folder_path = glob.glob(f'{heroes_folder}/{id}_*')
        if hero_folder_path:
            skill_folder_path = os.path.join(hero_folder_path[0], 'skill')
            os.makedirs(skill_folder_path, exist_ok=True)
            shutil.move(binary_filepath[0], os.path.join(skill_folder_path, f'{id}_AssetRef.bytes'))
current_dir = os.getcwd()
for extracted_folder in extracted_folders:
    src = os.path.join(zip_dir, extracted_folder)
    dst = os.path.join(current_dir, extracted_folder)
    shutil.move(src, dst)
for dir_file in os.listdir(zip_dir):
    file_path = os.path.join(zip_dir, dir_file)
    if os.path.isfile(file_path): os.remove(file_path)
    elif os.path.isdir(file_path) and dir_file not in extracted_folders: shutil.rmtree(file_path)
ui.stage('เช็ค/คลายบีบอัดไฟล์สกิลฮีโร่')
step_skill_prepare()
IMAGE_DIR = 'Tasks'
DST_XML = 'Ages/CommonActions/commonresource/Back.xml'
ALLOW_TRACK_NAMES = ['SetObjectDirectionTick', 'PlayAnimDuration', 'ChangeActorMeshDuration', 'ChangeHDHeightDuration']
CONDITION_GUID_BY_SKIN = {'15412': ('54bef446-7cce-4539-97a8-9a0cbd37563d', 'false'), '59901': '3965e0e3-dd4b-44b8-ba36-682488d46550', '17106': ''}
hero_map = {}
for line in heroes:
    line = line.strip()
    if not line: continue
    m = re.match('(\\d+)_', line)
    if m: hero_map[m.group(1)] = line
if not hero_map:
    ui.error('ไม่พบรายชื่อฮีโร่ (hero_map ว่าง)')
    exit()
skin_map = {}
for name in os.listdir(IMAGE_DIR):
    m = re.search('\\d+', name)
    if not m: continue
    skinid = m.group()
    heroid = skinid[:-2]
    if heroid in hero_map: skin_map[heroid] = skinid
if not skin_map:
    ui.error('ไม่พบสกินที่ตรงกับฮีโร่', IMAGE_DIR)
    exit()
with open(DST_XML, 'r', encoding='utf-8') as f: dst = f.read()
all_new_tracks = []
for heroid, skinid in skin_map.items():
    hero_folder = hero_map[heroid]
    if skinid == '59901': src_xml = os.path.join(hero_folder, 'skill', 'Back.xml')
    else: src_xml = os.path.join(hero_folder, 'skill', f'{skinid}_back.xml')
    if not os.path.exists(src_xml): continue
    with open(src_xml, 'r', encoding='utf-8') as f: src = f.read()
    tracks = []
    for t in re.findall('<Track\\b.*?</Track>', src, flags=re.S):
        for name in ALLOW_TRACK_NAMES:
            if f'trackName="{name}' in t:
                tracks.append(t)
                break
    base_skin_id = skinid[:-2] + '00'
    for t in tracks:
        if 'enabled=' in t: t = re.sub('enabled="false"', 'enabled="true"', t)
        if 'SkinAvatarFilterType=' in t: t = re.sub('SkinAvatarFilterType="\\d+"', 'SkinAvatarFilterType="9"', t)
        else: t = re.sub('(<Track\\b[^>]*)(>)', '\\1 SkinAvatarFilterType="9"\\2', t, count=1)
        if '<SkinOrAvatarList' in t: t = re.sub('<SkinOrAvatarList\\s+id="\\d+"\\s*/>', f'<SkinOrAvatarList id="{base_skin_id}"/>', t)
        else: t = t.replace('</Track>', f' <SkinOrAvatarList id="{base_skin_id}"/>\n</Track>', 1)
        if skinid in CONDITION_GUID_BY_SKIN:
            value = CONDITION_GUID_BY_SKIN[skinid]
            if value == '': pass
            else:
                if isinstance(value, tuple): new_guid, new_status = value
                else:
                    new_guid = value
                    new_status = None
                def replace_condition(m):
                    tag = m.group(0)
                    tag = re.sub('guid="[^"]+"', f'guid="{new_guid}"', tag)
                    if new_status is not None: tag = re.sub('status="(true|false)"', f'status="{new_status}"', tag)
                    return tag
                t = re.sub('<Condition\\b[^>]*/>', replace_condition, t)
        else: t = re.sub('<Condition\\s+id="0"\\s+guid="[^"]+"\\s+status="(true|false)"\\s*/>\\s*', '', t)
        all_new_tracks.append(t)
dst = dst.replace('</Action>', '\n'.join(all_new_tracks) + '\n</Action>', 1)
with open(DST_XML, 'w', encoding='utf-8') as f: f.write(dst)
print
round_data = []
all_avatar_ids = []
IMAGE_FOLDER = 'Tasks'
hero_prefix_list = []
hero_avatar_map = {}
for img in os.listdir(IMAGE_FOLDER):
    if not img.lower().endswith(('.jpg', '.png', '.jpeg', '.webp')): continue
    skinid = os.path.splitext(img)[0]
    if not skinid.isdigit(): continue
    heroid = skinid[:3]
    if heroid not in hero_prefix_list: hero_prefix_list.append(heroid)
    hero_avatar_map.setdefault(heroid, []).append(skinid)
    round_data.append({'heroid': heroid, 'skin_folder': skinid, 'avatar_ids': [skinid]})
    all_avatar_ids.append(skinid)
def create_avatar_list(ids): return '\n'.join((f'    <SkinOrAvatarList id="{i}" />' for i in ids))

def read_file_safely(filepath):
    with open(filepath, 'rb') as f:
        raw_data = f.read()
        result = chardet.detect(raw_data)
        encoding = result['encoding'] or 'utf-8'
    try: return raw_data.decode(encoding)
    except: return None

def find_event_bounds(lines, index):
    event_start = index
    event_end = index
    for up in range(index, -1, -1):
        if '<Event ' in lines[up]:
            event_start = up
            break
    for down in range(index, len(lines)):
        if '</Event>' in lines[down]:
            event_end = down
            break
    return (event_start, event_end)

def find_track_bounds(lines, event_start, event_end):
    track_start = None
    track_end = None
    for up in range(event_start, -1, -1):
        if '<Track ' in lines[up]:
            track_start = up
            break
    for down in range(event_end, len(lines)):
        if '</Track>' in lines[down]:
            track_end = down
            break
    return (track_start, track_end)

def extract_conditions(lines, track_start, track_end):
    if track_start is None or track_end is None: return []
    return [line.strip() for line in lines[track_start:track_end + 1] if line.strip().startswith('<Condition ')]

def extract_event_guid(line):
    match = re.search('guid="([^"]+)"', line)
    return match.group(1) if match else 'e259b449-5d23-617b-63a5-147eb474e3f3'

def insert_skin_path(prefab_path, skin_folder):
    parts = prefab_path.split('/')
    hero_index = None
    for i, p in enumerate(parts):
        if '_' in p and p.split('_')[0].isdigit():
            hero_index = i
            break
    if hero_index is None: return prefab_path
    if hero_index + 1 < len(parts) and parts[hero_index + 1].isdigit():
        old_skin = parts[hero_index + 1]
        parts.pop(hero_index + 1)
    parts.insert(hero_index + 1, skin_folder)
    return '/'.join(parts)

def get_existing_skin(prefab_path):
    parts = prefab_path.split('/')
    for i, p in enumerate(parts):
        if '_' in p and p.split('_')[0].isdigit():
            if i + 1 < len(parts) and parts[i + 1].isdigit(): return parts[i + 1]
    return None

def create_holiday_track(prefab_path, prefab_file, condition_lines, enabled_value, use_ref_value, event_guid):
    conditions_text = ''
    if condition_lines: conditions_text = '\n    '.join(condition_lines) + '\n    '
    track_normal = f'  <Track trackName="GetHolidayResourcePathTick" eventType="GetHolidayResourcePathTick" guid="95cf43e1-a94a-4b6d-a10e-079af17b888c" enabled="{enabled_value}" useRefParam="{use_ref_value}" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n    <Event eventName="GetHolidayResourcePathTick" time="0.000" isDuration="false" guid="{event_guid}">\n      <String name="holidayResourcePathPrefix" value="{prefab_path}.prefab" refParamName="" useRefParam="false" />\n      <String name="outPathParamName" value="{prefab_file}" refParamName="" useRefParam="false" />\n      <String name="outSoundEventParamName" value="" refParamName="" useRefParam="false" />\n    </Event>\n  </Track>'
    return track_normal

def process_file(filepath):
    xml = read_file_safely(filepath)
    if xml is None: return
    xml = xml.lstrip('\ufeff')
    xml = re.sub('^\\s*<\\?xml[^>]*\\?>\\s*', '', xml, flags=re.IGNORECASE)
    lines = xml.splitlines()
    modified = False
    i = 0
    processed_paths = set()
    while i < len(lines):
        line = lines[i]
        name_type = 'resourceName'
        if '<String name="prefabName"' in line: name_type = 'prefabName'
        elif '<String name="prefab"' in line: name_type = 'prefab'
        if ('<String name="resourceName"' in line or '<String name="prefabName"' in line or '<String name="prefab"' in line) and 'useRefParam="false"' in line and ('value="' in line):
            event_start, event_end = find_event_bounds(lines, i)
            event_guid = extract_event_guid(lines[event_start])
            track_start, track_end = find_track_bounds(lines, event_start, event_end)
            if track_start is None:
                i += 1
                continue
            track_line = lines[track_start]
            enabled_match = re.search('enabled="([^"]+)"', track_line)
            use_ref_match = re.search('useRefParam="([^"]+)"', track_line)
            enabled_value = enabled_match.group(1) if enabled_match else 'true'
            use_ref_value = use_ref_match.group(1) if use_ref_match else 'false'
            condition_lines = extract_conditions(lines, track_start, track_end)
            value_start = line.find('value="') + len('value="')
            value_end = line.find('"', value_start)
            prefab_path = line[value_start:value_end]
            if not (prefab_path.startswith('prefab_skill_effects/hero_skill_effects/') or prefab_path.startswith('Prefab_Skill_Effects/Hero_Skill_Effects/') or prefab_path.startswith('Prefab_Skill_Effects/Component_Effects/')):
                i += 1
                continue
            prefab_file = os.path.basename(prefab_path).lower()
            lines[i] = f'          <String name="{name_type}" value="" refParamName="{prefab_file}" useRefParam="true" />'
            key = (prefab_file.lower(), enabled_value, use_ref_value)
            if key not in processed_paths:
                track_text = create_holiday_track(prefab_path, prefab_file, condition_lines, enabled_value, use_ref_value, event_guid)
                lines.insert(track_start, track_text)
                processed_paths.add(key)
            modified = True
            i += 1
        i += 1
    if not modified: return
    with open(filepath, 'w', encoding='utf-8') as f: f.write('\n'.join(lines))

def main():
    folders = set()
    for hero_prefix in hero_prefix_list:
        for hero_name in heroes:
            if hero_name.startswith(hero_prefix + '_'):
                skill_folder = os.path.join(hero_name, 'skill')
                if os.path.exists(skill_folder): folders.add(skill_folder)
                break
    for folder in folders:
        files = glob.glob(os.path.join(folder, '*.xml'))
        for f in files: process_file(f)
databin_prepare()
if __name__ == '__main__': main()
image_folder = 'Tasks'
hero_skin_path = 'Databin/Client/Actor/heroSkin.bytes'
patch_file = 'แพท.txt'
FALLBACK_TO_HERO_PATH = {'52007'}
skin_guid_map = {'10611': ['ae11383c-b133-4eed-a72c-ac1490cda6ca'], '10620': ['4afd1a83-7712-4110-b876-ed1ef6b909e7', 'c65f5c8c-252f-45cf-ac2e-8db8111a9920', 'ba87253d-ce28-41ab-8390-c856bb239982', '7524d8a7-8bdd-49d0-a245-10628234b4c0'], '10915': ['1ecedc5d-32f8-4354-92f7-be5945adce6c', '19d10e46-9d43-4423-bce8-2ecf55afdddf', '786f1ad6-fd57-4adc-b724-9b335c23e7ad', 'fa965b6f-f67a-410f-ba49-25642d47be90', '2828468e-e25b-416e-a3a7-8a29b8886534', 'fb822b25-5916-4075-8d1e-e570f8432650', 'cd7a8869-e0ed-43ec-baf1-ebdf94d26342', 'f5d37fce-bde4-4d93-a434-e27453ea0dfd', '8e6fab3b-8028-4e01-a59f-a9288f6446a1', '2bebbe12-947f-4e1a-b72f-283c29f43837', '16e072f9-91e0-4dec-9d74-29de830b42fa'], '11119': ['cbb78f5d-9a5b-4f20-b7d0-ac47ef3fb7fe', 'c890e4ed-8300-4e21-8d66-757283ec3cc0', '3a9d13f2-98d9-4b70-83c3-d44e4c478d28', 'c890e4ed-8300-4e21-8d66-757283ec3cc0', '7d00e4cc-d6fb-468c-ae02-96619df46ba8', 'c890e4ed-8300-4e21-8d66-757283ec3cc0'], '11120': ['e9c9162e-1c28-42fd-9d71-a66630fca298', '11baf1ed-c5fd-426b-98d3-66f8913dad26', 'fa0ebee9-d00a-4268-a9fe-067e47f878e5', '75d6b4ae-c6c7-4052-88be-ddc52fb51693', '0f8e1373-9011-4612-a842-90684b157e73', 'e98fb390-bae5-49f7-8062-674afcc8bf74', '96dd17af-365c-45ec-b166-f61ac2db0814'], '11122': ['e9c9162e-1c28-42fd-9d71-a66630fca298', '11baf1ed-c5fd-426b-98d3-66f8913dad26', 'fa0ebee9-d00a-4268-a9fe-067e47f878e5', '75d6b4ae-c6c7-4052-88be-ddc52fb51693', '0f8e1373-9011-4612-a842-90684b157e73', 'e98fb390-bae5-49f7-8062-674afcc8bf74', '96dd17af-365c-45ec-b166-f61ac2db0814'], '11215': ['da6b85b7-ba6c-4bd4-a18a-7ecfe1f89c33', '48213834-5bcc-443f-a490-3932d9acc957', 'c890e4ed-8300-4e21-8d66-757283ec3cc0', '3061f73d-422a-4836-b671-205733129c25', '6e7d90e3-d052-4931-a6df-12ba660b9a74', 'b58e9e88-7c0b-4674-a70c-a0224f2b83dc', '151a4eeb-b067-43a8-a98a-7102ae1b2e75', '15542afb-64e8-4e45-ab7b-2c75c02dcd82', '3bc831d1-631a-4317-af82-09a0e62e7b2e', '19cc1bec-882c-48ce-a49e-1288cd9b7d7f', 'f0c45200-5871-4474-800c-66841f8ebbe3', 'c23a71dc-e8d9-43af-a976-506d69c20df9', 'cb65db87-cf0a-4d0f-aa9a-2282157ea642', '516c33b2-b135-4bf5-9032-1e94943ae4e0', 'c890e4ed-8300-4e21-8d66-757283ec3cc0', '46997204-582c-4f0f-9602-d8e86ed61e6f', 'a8904709-f7e2-4065-a8a4-27f92c488eea', '07aaa53e-e349-4630-85fd-ecd5cfd62e94', '7886ebf8-7e77-4ff5-9d2a-ca7b7412b3d4', '33a63da5-bb8e-4b7f-82aa-a3bcd6fb1f94', 'cdd21eb8-5e1b-4a6f-908c-df4c791af867', 'c890e4ed-8300-4e21-8d66-757283ec3cc0', '5038155c-d5b0-4e7e-b06e-24f43b92b079'], '12106': ['5fbeb06c-fdc5-49d0-b9f9-9e2d32921f68', 'd11506f9-7586-4a21-9c9a-15d0f53ce370'], '12313': ['e4d43a3c-4934-456e-849e-503718bf16ac', '96e0b152-1690-4753-a07c-54b9cfcf342c', '6aeed7db-02a8-47e7-8fce-34ae737eb6ad', 'ccc635be-98b9-46bb-8591-68082662eb04', 'e2945e26-1567-459d-9c2d-6775a928baf1', '34ff6ebe-439b-4db0-a161-a733b247d4ea'], '13118': ['b8a8a82e-16ab-4d7f-941e-bce12f9f05a9', 'ab9bc01c-0fbd-4763-8c96-3d813f3df929'], '13204': ['0334ba39-345c-47a0-a20b-79fb84a0ba28'], '13210': ['d692412c-a404-4786-bf7c-e776727418ee', '5797d451-1420-47ba-bbf1-25ba6fcbff3b', '5f05ee52-f084-4334-b710-8d9ca42e5eec', 'e5a09103-dc5f-4c4c-8b47-6fd6f42871ad', 'de1013df-2690-4ab3-907c-ffe449387b46', '059386f7-716f-40b7-a35b-b82b112d6ec6', 'aac205d6-202e-47d0-b2ff-62e077253759', '10c209fd-5625-45ba-9bed-949607ed9ec5', '07846138-c54c-4185-8942-3706f3f27fed', 'e2fd8919-1928-4e56-8591-5fbea124d3a5', '7d02fc49-3e77-44ba-838a-c601631ba8a2', '23416e97-9165-4795-aa98-913d39ed6894', '76d232da-e25d-4751-8157-1752e13c6943', '3895efef-b978-4b45-8580-34c3f9d28449', '0bd3d746-6014-4c69-9ce8-76e652471b67'], '13213': ['6a407c4d-3f86-46ef-b059-79cd473bb728', '9c86130d-5a0d-4188-ac69-e1e66bd7d041', '259c633a-21dd-47f6-8884-523e4f54089c', '448cb6dc-7d7d-456d-90ae-5252ca6b2d53', '55db32d5-3dd0-4590-b6ea-8f81e2c79d0d', '08997ed7-84c2-46d3-a51d-3f4c230bc6d7', '8245459d-f230-43a9-898a-b7a87cd3d9be', '2e6833a1-ef0f-49e7-906e-08cad6dfe350', '1d9918ce-f7e6-4512-8fb3-f5b29a8b6e55', 'd4cdf49f-10c8-4d0f-8d44-d9563d82d5d9', 'a6bc4ece-041a-4462-b5e1-66b2d14b19a4', '910c22e0-48e4-432f-8f24-3ee8d89e51b7', 'c7686851-bd57-40a1-a6bc-3cc8402cca4b', 'b61b3329-9e08-42fc-8c08-20987b21e195', 'd1939f1f-84aa-46f2-9322-abcc2231ad1a', '2047c4b8-aac8-4783-85b3-cbf425cd28da'], '13215': ['c7106037-35ac-4cd8-aa4d-d68a602ccace', '90888ae7-cabd-463c-ae4b-02ca31154bc8', 'f6a5111f-9d68-4175-a2ef-b3d35fe37798', '2363da25-2629-4914-b8d2-c516f7e2e141'], '14111': ['2a6ab8c3-3cba-4002-95c5-b9f3cfa702ef', 'fd20a444-1b70-42c0-94a6-4783d23ab256'], '14120': ['0b12992e-6cd8-4161-beae-56f7bb7154c8', '03d2a466-98d0-4147-98f6-4e5e76a59124', '4a9c4cf1-1200-4a50-9d89-444d747767e8', '7cecc66d-cb4e-4b48-a3d6-e33af19e0cff'], '15013': ['b73050c0-0afc-4e3b-98e2-6ffe12d3d489'], '15015': ['65cc4384-243a-4ae9-b321-e3eeb5f5fdd9'], '19016': ['74e4d070-1cab-4b8f-93e9-57638fd04652', 'c0c721f0-a034-4ab9-99c0-4d389e924f06', 'e8a5b5a0-5cbd-41ca-a72b-9b6f54db57bc', '836476bd-2a1b-4e1f-9ca1-a2c3571f70a1', '448a89d3-efe9-43f2-b1b4-fc03278c9537', '3ad54b82-0cd2-4e25-a981-a455a9b65300', '71e60be7-f05c-48cc-b5b8-bb8dff053afa', 'dc0ca169-d8bb-4af9-8f1e-79d6b2030c53', '4dd48e76-55c7-47ef-8c25-4fd0e3e8d63a', '0fdd6d88-7bbf-4613-b2af-e66268f93293', 'fbc26034-c13a-42bd-a4c1-17ec9692d4c3', '30e8f24a-d173-4657-b4f6-5ea8a1a23520', 'a32a4040-cc73-4a8c-9a1f-ce207c6cd63d', 'd7713da6-d26a-4db9-973e-72233f3ad3d0', '152e0647-9b9a-483b-977c-e9c034cde662', '3520f5fe-4164-469b-b471-177adb79b4d7', '11cbd298-dad4-43fb-9b9b-fc3e2d5d6004', '1d5598b6-3082-40e7-804b-7a0b149ab463', 'dee4cfbe-a20f-4887-b63f-5e56094d741e', 'a8420c7f-eb2d-4e1b-b831-5ba0fdd27404', 'e234e065-3ccd-4b35-8b1c-065e2d298808', '2fb88c4e-8fb3-48fc-804e-21a54f80005b', 'e01399f6-e228-43ab-a205-3cc336dbbcf4', 'd4718c08-90f1-4eb5-aa23-db2c1b8ed9e2', '06c9c77d-2059-4f40-a0d2-f1b5990f2a6f', 'cd33d7ae-3973-49ab-ad6c-fd88f1cba68c', '0fdd6d88-7bbf-4613-b2af-e66268f93293', 'ebb2208f-03ed-4c26-a141-66ac4321596f', 'fbc26034-c13a-42bd-a4c1-17ec9692d4c3', '30e8f24a-d173-4657-b4f6-5ea8a1a23520', 'a32a4040-cc73-4a8c-9a1f-ce207c6cd63d', '6b9feb3d-0e28-4e32-9489-4a0bfd8b8cad', '0f419793-de79-4f4e-ab29-93d9226ff671', 'a01f47d6-d740-4791-a8a5-da3d63acab0a', 'bca97db7-ae1d-4668-9754-f14802df8cff'], '19613': ['048fa3d8-2774-4940-8b9c-4a4504e23231'], '19908': ['2b06d854-3522-4e37-a3e0-bc101f070ea1', '4d48b2e0-4211-42d2-929c-11fcffe7ac5c', '4ce273d3-51d6-4fe0-8fbe-1ff46fefa576', 'b3cfc329-c442-4487-ab73-1d5ffcf3a8d7', 'fa28785b-d0b8-4dc1-9146-3f837328b7c8', 'b8efdab1-768d-4730-8514-a04d8c99d036', 'd82db5d1-8f81-41ae-9b2d-5b0946f36a79', '66764c24-b981-4641-b4fe-5ff253ae011b', '8fbf9be3-06c7-45f4-9104-2ab6dc682009', '5cc76b31-72cd-4cd4-a084-80056ee584c7', '4d38d6e5-653e-4f11-b31f-7c22ea5b68f9', 'aafff64a-47eb-4e19-9ad2-46bd31e2fa04'], '50108': ['20901971-67f0-4ec3-bffb-a65731be724a', '7071bac0-7080-43d6-bd14-9c90947a32c2', '107f6e23-36ae-42cf-8e15-ee7e3c25b8e9'], '50112': ['da352c69-5279-4663-909b-ed403b3a384b', '7ea0f41d-8255-48b9-9b2a-854b81eed635'], '50120': ['d136505d-d69f-49db-a6ae-c152feef01a5', '0ad83f02-29b9-4e7a-8717-afda09f2486e', '49340929-51b5-4f77-a49f-5ea05078e415', 'e8b6a4cc-5110-4fbd-9328-e50610027bcd', '061cc846-224d-4b4f-a63d-cfb9e050d5be', '63c075da-0dde-4053-ae1d-fc03db746ec2'], '52414': ['7c9f8e3d-5690-4565-977a-197e9f5ab1a9', '46f7fed7-e5f8-458b-9062-daefd550fca0', '7e4dac51-19db-405b-8098-7f3be4b6d83d', '254f9e7b-fe9b-4712-9c87-a0928477a26a', 'aba21800-cde2-4fb9-9ebf-9859009ba837'], '52417': ['7c9f8e3d-5690-4565-977a-197e9f5ab1a9'], '52710': ['0cfe9f21-5179-444a-ac53-29d4cd7cb639', 'eee76537-24d6-40a0-b7d0-299b2ff9e08c', '13a1338c-61aa-4dc8-b632-cdb7fcb9f845', '971840b0-a8ae-4c23-8def-573708a1a3d5', '872fd0de-f232-4725-baec-ca4bb8098c4a', '12932944-d310-4bb3-a36d-3444fcf419fa', '7eb0632f-3965-4195-a661-3d608d590e4a', '9c247f65-c1ff-4926-85be-fb1a28ddc002', '7ba26868-97f8-4b6d-9b96-5138d6e22a83', '97aaf6fd-1bb4-4c30-8338-73343bbc274c', 'ec36dcc5-3d58-4f19-805e-d969cad58255', 'ebfd73f9-0c37-4bef-8fb6-9cefa14864a8', '2948c3c2-2111-4de2-b140-040e694d6c31', 'f28d488c-825c-4687-b9cf-00f464e48299', '4faf35cf-abca-446c-9e70-ad629c1d77be', '2948c3c2-2111-4de2-b140-040e694d6c31', '2948c3c2-2111-4de2-b140-040e694d6c31'], '56301': ['7ec03c8d-2076-449b-bebf-1e26e68ab6c9', 'a77ee3e3-2a71-4939-b923-9cbe65e9f646', '862192de-979c-4d39-97e8-972f343003f3', '20472910-b1c5-4753-b4fe-3c8ac066d072', '90c9bb24-d19d-4b2c-94fc-3f8312060039', '2a472fcb-948d-4e5c-90ee-7b04480d1be0', 'a09e8fee-2237-4c1b-bb7b-83805b990b91', '2d14360b-be21-44ce-b55f-254e544ff351', '55a26130-78a5-4758-96f4-b8586cd68a42', 'dd676c63-7ad4-452a-8425-954ede0c201f'], '59802': ['438a2652-7363-4e58-a644-eea0cdd83901', 'f141ce5d-4952-4126-a1cc-b3bee111965f', '331b6a0d-7a4a-43b2-8a03-adb10e7b478b', 'c1d672f5-9c67-42a8-89b6-0bb75a650841', '40e22df2-2619-492d-8136-5156bfa8d04b', '8bb59885-b16e-4760-8fd3-60a2c36081b7', '39abe13a-af47-40c6-8d94-32c7359d2f75', 'cd566d0a-bea9-443f-a772-433387d89642', '3d1ae4e9-e279-4315-aa95-df66db6436d6', '455c57b6-4dab-4dfd-bfee-55a7351b9b83', '013f9374-415d-4a53-a455-656904e1964f', 'a90acfe6-aa28-4b9f-9068-2b568f113b71', '603ee670-6bdf-426a-a8bf-efcc133ee2f1', 'b4ce10f9-5e34-4549-9b12-f9f0f042f6ad', 'df08f69b-9c90-4f44-a5fd-b8286b4e211c', 'ee2987a6-ea43-4fd5-9b9e-47e9b326ba3d', 'd88f1154-6031-435f-abf3-4af11412d98d', '5fe3a369-47de-4bf3-8fb9-393d8e2bbe1c', '04996e3e-d1e5-4532-8f02-7a9af9741452', '6c5aaf9c-e48e-493b-bf1c-12c67ae652d0', '804a541e-c18f-486b-913d-4e36098c5cf5', '5d06de76-b898-47ad-bf8b-ceb0f1a268c9', '6571cc78-8a39-4a17-b70c-04f598245054', '601705cd-5d42-4593-9506-45f46a4acb67', '38a243d2-211d-426a-ae1b-db1d25e34a21', '290df82f-4df3-4f57-9b0d-d9785997aa4d', 'c569a38c-bcc4-4163-9b6f-5622abc00d50', '8861513b-bb58-4905-a780-9755793c753e', '35094278-62e3-4be5-a718-ab63a8123027', '9a9a5629-3075-47ce-8e42-14fcc85507c3', '081a3592-480c-4358-89f3-af8de3f07ba4', '58e4793a-e49f-4025-bdf5-e976a4195fc4', '099ee0c6-78dc-4354-aeae-0e96a0ef290e', 'ddc92ff0-3eb6-44e4-bb17-f72ba0559c4c', '08fa074c-63ef-4200-92f8-346092bbbe15', '803c5132-7d08-4db8-9832-f4d48c1a7332', 'f169456b-bd7d-41d4-be42-71688e116cdd', 'c8e2a8c8-458c-4c0b-a3bc-65a215ca966f', 'e6af8494-0ebe-41b1-9a5a-0ef1e12a4374', 'b587c92f-f47b-428c-a1c8-c103ebdc71f6', '5b249fd5-58a2-455d-957a-90f71295ca1a', '0eb4ad81-defb-4a1a-b54a-83d140d9ec87', '39eb56d7-f99d-40b2-9919-b8e77ed76bae', '1e05b7dc-0402-4cab-a71a-6c7d13423eb4', '0a499430-e042-4a23-a722-c90bcee74b95', '40885c91-4c9c-4f13-a75b-948c1a776037', '7998397c-5960-44ed-9962-d38a0d61c900', '622135c5-28df-48c2-a4c9-ccddea9d6916', '237b024e-79b0-4cac-a5b5-b736f578073a', '08504b60-42c1-4a65-a6c5-ac5d633f69af', 'b916efc0-3333-41c0-97d1-c10372b93438', '87cb9286-5563-49cf-aa5e-531b48c22c53', '7cbf3e0f-352d-4e27-976f-2594fab53f33', 'c1c6b07b-2af0-4177-9d35-525652a87f3b', 'f1b5d65f-5284-479b-a9a9-e5270d67c102', '49d9520b-f367-4c2e-87b8-5e57e1e49c19', '41d056db-3895-4f7d-b1c3-5e37b67031da', 'fc73a6b4-f32d-4709-8eae-aabb835e464d', 'e401cf41-6399-43e1-b957-94f10251dd58', '91fc5bb9-15bc-45f6-bd72-17b541181eda', 'eeb4c02b-146f-4788-a275-409d14f3890f', '9d488f21-eb87-432f-9b1a-a265f45f2f28', '22295c1b-6b01-45be-9183-afba64e3e94f', 'c30de0bb-1736-4aa9-a893-61284a36840f', '45852ebe-1bd4-4811-8db1-969f2589703f', '6b41b2ff-f473-4b6c-919e-5d657741b150', '6c2505a1-03b9-4b85-bbd9-38d65c0e941f', '88188fbd-8006-4c14-9cc2-1205be0bc7a2', '9f216d0c-552c-4bf1-9658-816960a79046', 'ee333ffb-0aee-4637-a9e9-d83584285d26', '42465376-b9d7-4ede-830d-408d64dcf9ce', '57d5f9f7-6a95-4332-a33e-539a0fbdf69c', 'f332532f-0934-468d-8953-bf8729d184fe', '95da79fb-005a-466a-919a-3ddc09cbb8c7', '74643ba6-c74d-4ba3-acbd-fdcac1d05b25', '61dbdab0-fab8-4961-96c3-551edaf470d4', '6179cb0b-a10d-4397-aebd-a6ea5c1bb3d4', 'ddf1e27d-cc0b-4f6a-9689-3fcb65c266bb', '11e093ab-7989-4818-ad66-3f369ac24631', '9217acbc-f624-4452-80ba-2877721d0cc5', '01094ce1-b09d-44ef-ab46-a3cb223c725d', '0878d1bd-6ced-445f-a3f9-10a1a24c92a5'], '59901': ['61df871a-850c-4a89-b70e-d76b8f74c6ac', '9a1a0c82-b690-41e1-93b4-ce3ff6a6ecb7', '4cb5bc4c-2098-48b3-9712-078f73fb41d7', 'ce718b7f-accf-4721-a763-93ed0de49fd5', 'cfbbcbe5-af04-4c6d-9596-07faad261605', '86219b6e-c336-4e12-b8b7-c31658545027', '82100141-8ca0-46c5-b959-23564e8f5a65', '9f2275fe-3ac9-4fa9-ade4-56612402c1a3', '193071bd-60d9-417a-8fd3-adc3e9b129ee', '12d7aef8-3082-4aba-b52d-9af5c9a9053e', '78615394-1765-40c5-b480-846eddecf8b1', 'eb3dd322-d92f-453b-98bb-e3d26f3765e1', '542de572-8bc1-400b-bb43-09f9320feb77', 'f61eb017-9d5c-4c48-9dd9-7f02f863f32f', 'f2fa08f9-761c-42f9-adca-4c231a8032c9', '623b54df-6ba1-4f1a-9853-0acf4c5fa54c', 'b9797072-59af-4b90-af8b-6b20f63955fe', 'e1df1d27-473e-40e2-aa3a-a9ab2dffe139', 'ecad8726-bd8a-4d08-bc0c-566ca0eac3cb', '75c9f770-b60b-4999-8311-1aeb9978b245', '73e2d26a-df00-4f12-b05b-5e1614eb4fcb', 'a03ee3c0-093c-4e10-9440-1359a47a683d', 'ddf0cdad-c3cf-44cd-8c3c-eb2006079438', '6ede3270-9e7a-4f26-b37f-f4a7240ddd8f', '21090537-1ddb-41f3-9719-f3ad4efb55bf', '6ac5b6a0-4b84-4388-9e50-75c023ae3a0d', '520dcd27-d9e8-4c63-b4f3-8bd058c39ac4', '23ab3f7c-1c33-44e4-91f3-4d0511e38273', '4520d0ba-18d9-4acc-bc80-a49da03e26b1', '3f59a2d7-c858-43ce-a6a3-0b5953ee1e2a', '96a3bb93-d697-4f1e-9d3c-e2b15f037b87', 'c2e40485-fa44-4c14-a09b-1d2e010bce50', '1f2d81a7-47bc-4ba1-8ea4-3f8d6631872c', 'f367f53c-2614-4451-8662-1d6c9abf8d19', 'a6d1759e-5e97-4897-97dc-df0f13b9070f', 'f51150fb-c68a-4fa4-9845-7f67ba2d2e7f', '4ac3908d-c3a8-4d88-b0de-63bd76e47d73', '3be2cbd6-b9a4-4ee6-9f63-7de827163d4f', '6a5f9d29-40b3-48bc-a366-bad0dbdd5a55'], '59903': ['86219b6e-c336-4e12-b8b7-c31658545027', 'e2fba3ec-bd0c-484d-abbd-db7903763f40', '9f2275fe-3ac9-4fa9-ade4-56612402c1a3', '193071bd-60d9-417a-8fd3-adc3e9b129ee', '1a43db55-7e55-4650-8fc8-485dc9388dd7', '52558401-faf3-433d-a266-0afec9828079', 'b0385f7f-12cb-448c-8229-9d3c0d84d745'], '13609': ['4919ffb7-209b-4b3f-95bb-6c2f5f776f57', '073ea237-d799-4e19-ba15-fb858a61e5bc'], '13706': ['7e6b69c3-4a8c-40e5-bbc7-971898233929', '3c768b7e-4dda-4bc8-9684-82f92dfe89b8', '7e6b69c3-4a8c-40e5-bbc7-971898233929', 'aaa5bab4-80b1-49b1-a784-a1a786721b64', '13f98c0c-0c95-4e18-aeb2-1fef43e76e8b', '8dec981d-765a-43f3-a114-2fe8e67ce247', '13f98c0c-0c95-4e18-aeb2-1fef43e76e8b', '13145846-6c9b-49e3-afa4-208d0c09783c', '13f98c0c-0c95-4e18-aeb2-1fef43e76e8b', 'c7791c18-7291-49df-977d-9fc5a5d93245'], '15611': ['c42c43de-4c89-4c00-9e34-6f10572e648d', '497fa741-ae8e-4688-a18f-afbdd67ae822', '0633280e-6e09-4e92-afc9-48d31a741cc8', 'bb1fa572-ee15-4620-816d-aac0b45e6b28', 'f45e8919-bebc-4616-b6a2-563c40570f2c', '386b9618-8fca-4a28-93f7-082f2115693a', 'e297b48e-2764-4c85-af78-3fcf1fd1676e', 'dc3030b3-9224-4e74-8493-4ba495f43d0a'], '15710': ['cba92aa3-5ae1-42d5-aaea-901487aabf7a'], '15903': ['c9ca637a-ab4c-41b8-8abb-05405b59f6dd', 'd21b2c1d-f7f5-4cdd-a3c1-5469ca25624d', 'bead084f-d833-4191-8222-04d4fa8bae69', '05d7834e-970f-4728-bbf3-043d9bab51de', '279a37fb-911c-4622-80b2-d1af3d73e486', 'a0fe32a7-335e-46bf-9c89-e8eda6531e67', 'f28b769b-08cd-4bea-a148-11353104893a', 'c3be4fb1-0fe0-4289-997c-0097e8ae2132', 'eee0ccfa-5409-4fe4-974a-9bcb4659051a', '86fd6b6e-bb4f-45c0-9fb7-b4edc915195f', '57b695d6-362f-4e64-a938-608e72a59fdb', 'd393f36d-2f39-47b0-89be-a726b97560b9'], '16707': ['cf2fea9c-9cd1-4706-8245-426450b1978b', 'd8f53127-3348-410b-af89-76054c4a84af', 'd8f53127-3348-410b-af89-76054c4a84af', '817e473d-e7ad-4d3c-98e3-208f37995506'], '17408': ['e26fb4da-d30a-4a1c-b584-2e3377ff2860', '91728731-2681-40a9-80dc-71d2d8aa7080', 'b7a9788e-9089-4d5a-a088-0fd3ea8c1da8', 'a51f151a-5580-4e94-b08b-81f5b146b878'], '50119': ['4aefda46-d5fd-4c4b-bab8-0b130579f2e0', '887a0db8-4977-46e6-9144-41faff6f30ab', '47168469-dd40-4e75-9419-f1b05a480256', 'ca6bfd94-03e9-45fb-8b3b-6a2df022e01a', '1a8e4d1e-ef95-4de4-ae08-5ef0ef63e019', '4aefda46-d5fd-4c4b-bab8-0b130579f2e0', 'f5dbe7f7-0a19-4e20-a64a-a10373920514', 'b0324d75-bace-431f-a10f-6bb5dd72ea6f', 'c61736a6-2ec7-478c-aceb-ba3bc3bd575a', '64f872de-2337-4b13-a529-57bd6785d29a', '4c3b0a17-4f1a-4db6-a804-1d718debfce1', '1a8e4d1e-ef95-4de4-ae08-5ef0ef63e019', '4aefda46-d5fd-4c4b-bab8-0b130579f2e0', 'ff0b995c-b977-48a9-9dbe-bdd93e1e49cb', '9759aa8b-8847-40a1-999a-b64e47ae8883', '75b1e593-3371-4ef3-b65a-5e85147ab51f', 'e0d8044e-5dfa-41a1-924d-22ce887ad389', '478fb198-b84e-4d15-bbf1-5ff83bf5b9c9', 'd37d7ef5-be51-435c-a42f-275ecb93c7aa'], '53107': ['fbc857c7-148f-4e3f-971b-866741b76c0f', 'f6ade9c1-8bab-4bd8-a481-2e3da84760ee'], '59804': ['331b6a0d-7a4a-43b2-8a03-adb10e7b478b', 'c1d672f5-9c67-42a8-89b6-0bb75a650841', '40e22df2-2619-492d-8136-5156bfa8d04b', '8bb59885-b16e-4760-8fd3-60a2c36081b7', '39abe13a-af47-40c6-8d94-32c7359d2f75', 'cd566d0a-bea9-443f-a772-433387d89642', '3d1ae4e9-e279-4315-aa95-df66db6436d6', '455c57b6-4dab-4dfd-bfee-55a7351b9b83', '013f9374-415d-4a53-a455-656904e1964f', 'a90acfe6-aa28-4b9f-9068-2b568f113b71', '603ee670-6bdf-426a-a8bf-efcc133ee2f1', 'b4ce10f9-5e34-4549-9b12-f9f0f042f6ad', 'df08f69b-9c90-4f44-a5fd-b8286b4e211c', 'ee2987a6-ea43-4fd5-9b9e-47e9b326ba3d', 'd88f1154-6031-435f-abf3-4af11412d98d', '5fe3a369-47de-4bf3-8fb9-393d8e2bbe1c', 'deca7561-772c-4523-9c45-4daed4f0542b', '04996e3e-d1e5-4532-8f02-7a9af9741452', '6c5aaf9c-e48e-493b-bf1c-12c67ae652d0', '804a541e-c18f-486b-913d-4e36098c5cf5', '5d06de76-b898-47ad-bf8b-ceb0f1a268c9', '6571cc78-8a39-4a17-b70c-04f598245054', '601705cd-5d42-4593-9506-45f46a4acb67', '38a243d2-211d-426a-ae1b-db1d25e34a21', '290df82f-4df3-4f57-9b0d-d9785997aa4d', 'c569a38c-bcc4-4163-9b6f-5622abc00d50', '8861513b-bb58-4905-a780-9755793c753e', '35094278-62e3-4be5-a718-ab63a8123027', '9a9a5629-3075-47ce-8e42-14fcc85507c3', '081a3592-480c-4358-89f3-af8de3f07ba4', '58e4793a-e49f-4025-bdf5-e976a4195fc4', '099ee0c6-78dc-4354-aeae-0e96a0ef290e', 'ddc92ff0-3eb6-44e4-bb17-f72ba0559c4c', '08fa074c-63ef-4200-92f8-346092bbbe15', '803c5132-7d08-4db8-9832-f4d48c1a7332', 'f169456b-bd7d-41d4-be42-71688e116cdd', 'c8e2a8c8-458c-4c0b-a3bc-65a215ca966f', 'e6af8494-0ebe-41b1-9a5a-0ef1e12a4374', 'b587c92f-f47b-428c-a1c8-c103ebdc71f6', '5b249fd5-58a2-455d-957a-90f71295ca1a', '0eb4ad81-defb-4a1a-b54a-83d140d9ec87', '39eb56d7-f99d-40b2-9919-b8e77ed76bae', '1e05b7dc-0402-4cab-a71a-6c7d13423eb4', '0a499430-e042-4a23-a722-c90bcee74b95', '40885c91-4c9c-4f13-a75b-948c1a776037', '7998397c-5960-44ed-9962-d38a0d61c900', '622135c5-28df-48c2-a4c9-ccddea9d6916', '237b024e-79b0-4cac-a5b5-b736f578073a', '08504b60-42c1-4a65-a6c5-ac5d633f69af', 'b916efc0-3333-41c0-97d1-c10372b93438', '87cb9286-5563-49cf-aa5e-531b48c22c53', '7cbf3e0f-352d-4e27-976f-2594fab53f33', 'c1c6b07b-2af0-4177-9d35-525652a87f3b', 'f1b5d65f-5284-479b-a9a9-e5270d67c102', '49d9520b-f367-4c2e-87b8-5e57e1e49c19', '41d056db-3895-4f7d-b1c3-5e37b67031da', 'fc73a6b4-f32d-4709-8eae-aabb835e464d', 'e401cf41-6399-43e1-b957-94f10251dd58', '91fc5bb9-15bc-45f6-bd72-17b541181eda', 'eeb4c02b-146f-4788-a275-409d14f3890f', '9d488f21-eb87-432f-9b1a-a265f45f2f28', 'dfc43cac-3d60-4aee-a0b8-d2d90a3e1996', '63cda72b-ce17-48ae-92ff-8453b0e7c2d3']}

def load_hero_names():
    hero_dict = {}
    for line in heroes:
        line = line.strip()
        if '_' in line:
            prefix, name = line.split('_', 1)
            hero_dict[prefix] = name
    return hero_dict

def load_patch_version():
    try:
        with open(patch_file, 'r', encoding='utf-8') as f: return f.read().strip()
    except: return ''

def get_all_skin_ids():
    skin_ids = []
    for f in glob.glob(os.path.join(image_folder, '*')):
        name, ext = os.path.splitext(os.path.basename(f))
        if ext.lower() in ('.jpg', '.png', '.jpeg', '.webp') and name.isdigit(): skin_ids.append(name)
    return skin_ids
def skinid_to_bytes(skinid: str) -> bytes: return struct.pack('<I', int(skinid))

def skin_has_icons(skinid: str, icon_keys) -> bool:
    if not os.path.exists(hero_skin_path): return False
    try:
        with open(hero_skin_path, 'rb') as f: data = f.read()
        skin_bytes = struct.pack('<H', int(skinid))
        pos = data.find(skin_bytes)
        if pos == -1: return False
        length_pos = pos - 4
        if length_pos < 0: return False
        length = struct.unpack('<I', data[length_pos:length_pos + 4])[0]
        block = data[length_pos:length_pos + length]
        for icon in icon_keys:
            if icon in block: return True
        return False
    except: return False
ICON_DIALOGUE = (b'Skin_Icon_Dialogue', b'Skin_Icon_Skill')
ICON_SOUNDEFFECT = (b'Skin_Icon_SoundEffect', b'Skin_Icon_Dialogue')

def get_dialogue_skin_ids(all_skin_ids):
    result = set()
    for sid in all_skin_ids:
        if skin_has_icons(sid, ICON_DIALOGUE): result.add(sid)
    return result

def get_soundeffect_skin_ids(all_skin_ids):
    result = set()
    for sid in all_skin_ids:
        if skin_has_icons(sid, ICON_SOUNDEFFECT): result.add(sid)
    return result

def choose_component_suffix(base_id):
    config = SPECIAL_COMPONENT_SKINS.get(base_id)
    if config is None: return f'{base_id}_5'
    if isinstance(config, dict):
        names = list(config.keys())
        if base_id not in _SKIN_CHOICES: k_ask_special(base_id)
        sel = _SKIN_CHOICES.get(base_id, '')
        if not sel:
            if base_id in FALLBACK_TO_HERO_PATH: return None
            return f'{base_id}_5'
        if sel.isdigit() and 1 <= int(sel) <= len(names): return config[names[int(sel) - 1]]
        return None

def process_files(dir_path, skin_id, prefix, hero_name):
    patch_version = load_patch_version()
    base_id = skin_id[:5]
    selected_suffix = None
    if base_id in SPECIAL_COMPONENT_SKINS: selected_suffix = choose_component_suffix(base_id)
    for root_dir, dirs, files in os.walk(dir_path):
        for file in files:
            if not (file.endswith('.xml') or file.endswith('.bytes')): continue
            file_path = os.path.join(root_dir, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            try:
                with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            except: continue
            content = re.sub('"bAllowEmptyEffect" value="true"', '"bAllowEmptyEffect" value="false"', content, flags=re.I)
            def replace_track(match):
                track_text = match.group(0)
                if base_id in SPECIAL_COMPONENT_SKINS:
                    suffix = selected_suffix
                    if suffix is None: track_text = re.sub(f'(?i)prefab_skill_effects/hero_skill_effects/{prefix}_{hero_name}(?!/{skin_id})', f'prefab_skill_effects/hero_skill_effects/{prefix}_{hero_name}/{skin_id}', track_text)
                    else:
                        component_path = f'Prefab_Skill_Effects/Component_Effects/{base_id}/{suffix}/'
                        track_text = re.sub(f'(?i)prefab_skill_effects/hero_skill_effects/{prefix}_{hero_name}/?', component_path, track_text)
                        track_text = re.sub(f'(?i)Prefab_Skill_Effects/Component_Effects/{base_id}/{base_id}_\\d+/?', component_path, track_text)
                else:
                    track_text = re.sub(f'(?i)prefab_skill_effects/hero_skill_effects/{prefix}_{hero_name}(?!/{skin_id})', f'prefab_skill_effects/hero_skill_effects/{prefix}_{hero_name}/{skin_id}', track_text)
                    track_text = re.sub(f'(?i)(prefab_skill_effects/hero_skill_effects/{prefix}_{hero_name}/)(?!{skin_id}/)({skin_id}_)', f'\\g<1>{skin_id}/\\g<2>', track_text)
                return track_text
            content = re.sub('<Track\\b[^>]*>.*?</Track>', replace_track, content, flags=re.I | re.S)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))

def process_skin_and_event(dir_path, skin_id):
    guid_list = skin_guid_map.get(skin_id[:5], [])
    for root_dir, _, files in os.walk(dir_path):
        for file in files:
            if not file.endswith('.xml'): continue
            xml_file = os.path.join(root_dir, file)
            try:
                tree = ET.parse(xml_file)
                root = tree.getroot()
                changed = False
                for track in root.findall('.//Track'):
                    guid = track.get('guid')
                    if guid and guid in guid_list: continue
                    for tag in track.findall('.//SkinOrAvatarList'):
                        if tag.get('id') == skin_id:
                            tag.set('id', skin_id[:-2] + '00')
                            changed = True
                    for tag in track.findall(".//int[@name='skinId']"):
                        if tag.get('value') == skin_id:
                            tag.set('value', skin_id[:-2] + '00')
                            changed = True
                    for array in track.findall(".//Array[@name='skinIdArray']"):
                        for item in array.findall('int'):
                            if item.get('value') == skin_id:
                                item.set('value', skin_id[:-2] + '00')
                                changed = True
                if changed: tree.write(xml_file, encoding='utf-8', xml_declaration=True)
            except: pass

def process_xml_files(dir_path, skin_id):
    short_id = skin_id[-2:].lstrip('0')
    for xml_file in glob.glob(os.path.join(dir_path, '*.xml')):
        try:
            tree = ET.parse(xml_file)
            root = tree.getroot()
            changed = False
            for string in root.findall(".//String[@name='eventName']"):
                value = string.get('value')
                if value and f'_Skin{short_id}' not in value:
                    string.set('value', value + f'_Skin{short_id}')
                    changed = True
            if changed: tree.write(xml_file, encoding='utf-8', xml_declaration=True)
        except: pass

def run_modding():
    hero_dict = load_hero_names()
    all_skin_ids = get_all_skin_ids()
    dialogue_skin_ids = get_dialogue_skin_ids(all_skin_ids)
    soundeffect_skin_ids = get_soundeffect_skin_ids(all_skin_ids)
    for skin_id in all_skin_ids:
        prefix = skin_id[:3]
        hero_name = hero_dict.get(prefix)
        if not hero_name: continue
        dir_path = f'{prefix}_{hero_name}/skill'
        if not os.path.isdir(dir_path): continue
        base_id = skin_id[:5]
        if skin_id in dialogue_skin_ids:
            process_files(dir_path, skin_id, prefix, hero_name)
            process_skin_and_event(dir_path, skin_id)
            process_skin_and_event('Ages/CommonActions', skin_id)
        if skin_id in soundeffect_skin_ids: process_xml_files(dir_path, skin_id)
databin_prepare()
if __name__ == '__main__': run_modding()
dir_path = '130_GongBenWuZang/skill'
target_files = ['S2.xml', 'S21.xml', 'S22.xml', 'S2B1_13011.xml', 'S2B2_13011.xml', 'S2B3_13011.xml']
patterns = [('"skinId" value="13000"', f'"skinId" value="13011"'), ('<Track trackName="T2skin美术true" eventType="CheckSkinIdTick" guid="cea185dc-6db5-47e8-9a5f-fbf0f2aabacb" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\\n      <Event eventName="CheckSkinIdTick" time="0.000" isDuration="false" guid="df5f721f-659b-4ce7-8ae0-a869b902e35e">\\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\\n        <int name="skinId" value="13011" refParamName="" useRefParam="false" />\\n        <bool name="bSkipLogicCheck" value="true" refParamName="" useRefParam="false" />\\n      </Event>\\n    </Track>', f'<Track trackName="T2skin美术true" eventType="CheckSkinIdTick" guid="cea185dc-6db5-47e8-9a5f-fbf0f2aabacb" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n      <Event eventName="CheckSkinIdTick" time="0.000" isDuration="false" guid="df5f721f-659b-4ce7-8ae0-a869b902e35e">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <int name="skinId" value="13000" refParamName="" useRefParam="false" />\n        <bool name="bSkipLogicCheck" value="true" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>'), ('<Track trackName="T2skin美术true" eventType="CheckSkinIdTick" guid="753f3471-d461-40e5-b0d9-9305c2d4615d" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\\n      <Event eventName="CheckSkinIdTick" time="0.000" isDuration="false" guid="d302841f-faf8-4336-9895-50109a87ca31">\\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\\n        <int name="skinId" value="13011" refParamName="" useRefParam="false" />\\n        <bool name="bSkipLogicCheck" value="true" refParamName="" useRefParam="false" />\\n      </Event>\\n    </Track>', f'<Track trackName="T2skin美术true" eventType="CheckSkinIdTick" guid="753f3471-d461-40e5-b0d9-9305c2d4615d" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n      <Event eventName="CheckSkinIdTick" time="0.000" isDuration="false" guid="d302841f-faf8-4336-9895-50109a87ca31">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <int name="skinId" value="13000" refParamName="" useRefParam="false" />\n        <bool name="bSkipLogicCheck" value="true" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>'), ('<Track trackName="T2skin美术true" eventType="CheckSkinIdTick" guid="1d2453a9-f234-4489-90f4-dde12f642d17" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\\n      <Event eventName="CheckSkinIdTick" time="0.000" isDuration="false" guid="77eedf3b-88d2-466f-b13c-d8e44504dc8d">\\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\\n        <int name="skinId" value="13011" refParamName="" useRefParam="false" />\\n        <bool name="bSkipLogicCheck" value="true" refParamName="" useRefParam="false" />\\n      </Event>\\n    </Track>', f'<Track trackName="T2skin美术true" eventType="CheckSkinIdTick" guid="1d2453a9-f234-4489-90f4-dde12f642d17" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n      <Event eventName="CheckSkinIdTick" time="0.000" isDuration="false" guid="77eedf3b-88d2-466f-b13c-d8e44504dc8d">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <int name="skinId" value="13000" refParamName="" useRefParam="false" />\n        <bool name="bSkipLogicCheck" value="true" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>')]
for file_name in target_files:
    file_path = os.path.join(dir_path, file_name)
    if not os.path.isfile(file_path):
        print
        continue
    with open(file_path, 'r', encoding='utf-8') as f: content = f.read()
    modified_content = content
    for find_pattern, replace_pattern in patterns: modified_content = re.sub(find_pattern, replace_pattern, modified_content, flags=re.I)
    with open(file_path, 'w', encoding='utf-8') as f: f.write(modified_content)
dir_path = '131_LiBai/skill'
image_folder = 'Tasks'
required_image = '13118'
targets = {'U1E7.xml': '    <Track trackName="TriggerParticleTick0" eventType="TriggerParticleTick" guid="28032e7b-8801-49b3-873d-632c3f381e1c" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Event eventName="TriggerParticleTick" time="0.000" isDuration="false" guid="dce5d4cd-df91-4571-8b74-9dd8deb9b0cb">\n        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />\n        <bool name="bForceShowParticle" value="false" refParamName="" useRefParam="false" />\n        <uint name="RefLiteBulletID" value="0" refParamName="" useRefParam="false" />\n        <bool name="bDonotAttackToMesh" value="false" refParamName="" useRefParam="false" />\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false" />\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/131_LiBai/13118/libai_hurt_01" refParamName="" useRefParam="false" />\n        <String name="resourceName2" value="" refParamName="" useRefParam="false" />\n        <String name="resourceName3" value="" refParamName="" useRefParam="false" />\n        <int name="resConfigId1" value="0" refParamName="" useRefParam="false" />\n        <int name="resConfigId2" value="0" refParamName="" useRefParam="false" />\n        <int name="resConfigId3" value="0" refParamName="" useRefParam="false" />\n        <float name="lifeTime" value="1.000" refParamName="" useRefParam="false" />\n        <String name="bindPointName" value="" refParamName="" useRefParam="false" />\n        <bool name="dontShowIfNoBindPoint" value="false" refParamName="" useRefParam="false" />\n        <Vector3 name="bindPosOffset" x="0.000" y="1.000" z="0.000" refParamName="" useRefParam="false" />\n        <bool name="bIsBindPosYRelateBeHitHeight" value="false" refParamName="" useRefParam="false" />\n        <EulerAngle name="bindRotOffset" x="0.000" y="0.000" z="0.000" refParamName="" useRefParam="false" />\n        <Vector3 name="scaling" x="1.000" y="1.000" z="1.000" refParamName="" useRefParam="false" />\n        <bool name="useScalingInt" value="false" refParamName="" useRefParam="false" />\n        <Vector3i name="scalingInt" x="10000" y="10000" z="10000" refParamName="" useRefParam="false" />\n        <bool name="bUseRealScaling" value="false" refParamName="" useRefParam="false" />\n        <bool name="bOnlyScaleRoot" value="false" refParamName="" useRefParam="false" />\n        <bool name="bEnableOptCull" value="true" refParamName="" useRefParam="false" />\n        <bool name="bBullerPosDir" value="false" refParamName="" useRefParam="false" />\n        <bool name="bUseHeroLocalForward" value="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="lookTargetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false" />\n        <bool name="applyActionSpeedToParticle" value="true" refParamName="" useRefParam="false" />\n        <bool name="applyActionSpeedToAnimation" value="true" refParamName="" useRefParam="false" />\n        <int name="extend" value="10" refParamName="" useRefParam="false" />\n        <bool name="bOnlyFollowPos" value="false" refParamName="" useRefParam="false" />\n        <bool name="b1stTickParentRot" value="false" refParamName="" useRefParam="false" />\n        <bool name="bRotateFollowCamera" value="false" refParamName="" useRefParam="false" />\n        <bool name="bRandomRotation" value="false" refParamName="" useRefParam="false" />\n        <EulerAngle name="randRotBegin" x="0.000" y="0.000" z="0.000" refParamName="" useRefParam="false" />\n        <EulerAngle name="randRotEnd" x="0.000" y="0.000" z="0.000" refParamName="" useRefParam="false" />\n        <bool name="bUseTargetSkinEffect" value="false" refParamName="" useRefParam="false" />\n        <bool name="bBulletPos" value="false" refParamName="" useRefParam="false" />\n        <bool name="bBulletDir" value="false" refParamName="" useRefParam="false" />\n        <int name="particleScaleGrow" value="0" refParamName="" useRefParam="false" />\n        <Enum name="ReplacementUsage" value="0" EnumValue="无" refParamName="" useRefParam="false" />\n        <Enum name="ReplacementSubUsage" value="0" EnumValue="无" refParamName="" useRefParam="false" />\n        <bool name="bNoDynamicLod" value="false" refParamName="" useRefParam="false" />\n        <bool name="bMeshResouce" value="false" refParamName="" useRefParam="false" />\n        <bool name="bAllowEmptyEffect" value="false" refParamName="" useRefParam="false" />\n        <bool name="bActionCtrlObjs" value="false" refParamName="" useRefParam="false" />\n        <bool name="bInvisibleSelf" value="false" refParamName="" useRefParam="false" />\n        <bool name="bInvisibleEnemy" value="false" refParamName="" useRefParam="false" />\n        <bool name="bInvisibleTeamNotSelf" value="false" refParamName="" useRefParam="false" />\n        <bool name="bReverseXWhenCameraMirro" value="false" refParamName="" useRefParam="false" />\n        <bool name="bNewbieCombatSkillGuideOnly" value="false" refParamName="" useRefParam="false" />\n        <bool name="bUseMasterSkinId" value="false" refParamName="" useRefParam="false" />\n        <bool name="bForceIngoreCull" value="false" refParamName="" useRefParam="false" />\n        <bool name="bRevertZIn5v5" value="false" refParamName="" useRefParam="false" />\n        <bool name="bAttachToParentWhenBindPointNameIsNull" value="false" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    <Track trackName="TriggerParticleTick0" eventType="TriggerParticleTick" guid="37c266a6-ff31-4417-9b22-82ef43472c3b" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Event eventName="TriggerParticleTick" time="0.000" isDuration="false" guid="039903b8-7bd3-47af-8462-00b57ed7548d">\n        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />\n        <bool name="bForceShowParticle" value="false" refParamName="" useRefParam="false" />\n        <uint name="RefLiteBulletID" value="0" refParamName="" useRefParam="false" />\n        <bool name="bDonotAttackToMesh" value="false" refParamName="" useRefParam="false" />\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false" />\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/131_LiBai/13118/libai_hurt_01" refParamName="" useRefParam="false" />\n        <String name="resourceName2" value="" refParamName="" useRefParam="false" />\n        <String name="resourceName3" value="" refParamName="" useRefParam="false" />\n        <int name="resConfigId1" value="0" refParamName="" useRefParam="false" />\n        <int name="resConfigId2" value="0" refParamName="" useRefParam="false" />\n        <int name="resConfigId3" value="0" refParamName="" useRefParam="false" />\n        <float name="lifeTime" value="1.000" refParamName="" useRefParam="false" />\n        <String name="bindPointName" value="" refParamName="" useRefParam="false" />\n        <bool name="dontShowIfNoBindPoint" value="false" refParamName="" useRefParam="false" />\n        <Vector3 name="bindPosOffset" x="0.000" y="1.000" z="0.000" refParamName="" useRefParam="false" />\n        <bool name="bIsBindPosYRelateBeHitHeight" value="false" refParamName="" useRefParam="false" />\n        <EulerAngle name="bindRotOffset" x="0.000" y="72.000" z="0.000" refParamName="" useRefParam="false" />\n        <Vector3 name="scaling" x="1.000" y="1.000" z="1.000" refParamName="" useRefParam="false" />\n        <bool name="useScalingInt" value="false" refParamName="" useRefParam="false" />\n        <Vector3i name="scalingInt" x="10000" y="10000" z="10000" refParamName="" useRefParam="false" />\n        <bool name="bUseRealScaling" value="false" refParamName="" useRefParam="false" />\n        <bool name="bOnlyScaleRoot" value="false" refParamName="" useRefParam="false" />\n        <bool name="bEnableOptCull" value="true" refParamName="" useRefParam="false" />\n        <bool name="bBullerPosDir" value="false" refParamName="" useRefParam="false" />\n        <bool name="bUseHeroLocalForward" value="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="lookTargetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false" />\n        <bool name="applyActionSpeedToParticle" value="true" refParamName="" useRefParam="false" />\n        <bool name="applyActionSpeedToAnimation" value="true" refParamName="" useRefParam="false" />\n        <int name="extend" value="10" refParamName="" useRefParam="false" />\n        <bool name="bOnlyFollowPos" value="false" refParamName="" useRefParam="false" />\n        <bool name="b1stTickParentRot" value="false" refParamName="" useRefParam="false" />\n        <bool name="bRotateFollowCamera" value="false" refParamName="" useRefParam="false" />\n        <bool name="bRandomRotation" value="false" refParamName="" useRefParam="false" />\n        <EulerAngle name="randRotBegin" x="0.000" y="0.000" z="0.000" refParamName="" useRefParam="false" />\n        <EulerAngle name="randRotEnd" x="0.000" y="0.000" z="0.000" refParamName="" useRefParam="false" />\n        <bool name="bUseTargetSkinEffect" value="false" refParamName="" useRefParam="false" />\n        <bool name="bBulletPos" value="false" refParamName="" useRefParam="false" />\n        <bool name="bBulletDir" value="false" refParamName="" useRefParam="false" />\n        <int name="particleScaleGrow" value="0" refParamName="" useRefParam="false" />\n        <Enum name="ReplacementUsage" value="0" EnumValue="无" refParamName="" useRefParam="false" />\n        <Enum name="ReplacementSubUsage" value="0" EnumValue="无" refParamName="" useRefParam="false" />\n        <bool name="bNoDynamicLod" value="false" refParamName="" useRefParam="false" />\n        <bool name="bMeshResouce" value="false" refParamName="" useRefParam="false" />\n        <bool name="bAllowEmptyEffect" value="false" refParamName="" useRefParam="false" />\n        <bool name="bActionCtrlObjs" value="false" refParamName="" useRefParam="false" />\n        <bool name="bInvisibleSelf" value="false" refParamName="" useRefParam="false" />\n        <bool name="bInvisibleEnemy" value="false" refParamName="" useRefParam="false" />\n        <bool name="bInvisibleTeamNotSelf" value="false" refParamName="" useRefParam="false" />\n        <bool name="bReverseXWhenCameraMirro" value="false" refParamName="" useRefParam="false" />\n        <bool name="bNewbieCombatSkillGuideOnly" value="false" refParamName="" useRefParam="false" />\n        <bool name="bUseMasterSkinId" value="false" refParamName="" useRefParam="false" />\n        <bool name="bForceIngoreCull" value="false" refParamName="" useRefParam="false" />\n        <bool name="bRevertZIn5v5" value="false" refParamName="" useRefParam="false" />\n        <bool name="bAttachToParentWhenBindPointNameIsNull" value="false" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    <Track trackName="TriggerParticleTick0" eventType="TriggerParticleTick" guid="cba73093-38fb-4524-9206-891ee81a012e" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Event eventName="TriggerParticleTick" time="0.000" isDuration="false" guid="0dff7684-65b9-4cbb-9cdc-e6f97b0ab525">\n        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />\n        <bool name="bForceShowParticle" value="false" refParamName="" useRefParam="false" />\n        <uint name="RefLiteBulletID" value="0" refParamName="" useRefParam="false" />\n        <bool name="bDonotAttackToMesh" value="false" refParamName="" useRefParam="false" />\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false" />\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/131_LiBai/13118/libai_hurt_01" refParamName="" useRefParam="false" />\n        <String name="resourceName2" value="" refParamName="" useRefParam="false" />\n        <String name="resourceName3" value="" refParamName="" useRefParam="false" />\n        <int name="resConfigId1" value="0" refParamName="" useRefParam="false" />\n        <int name="resConfigId2" value="0" refParamName="" useRefParam="false" />\n        <int name="resConfigId3" value="0" refParamName="" useRefParam="false" />\n        <float name="lifeTime" value="1.000" refParamName="" useRefParam="false" />\n        <String name="bindPointName" value="" refParamName="" useRefParam="false" />\n        <bool name="dontShowIfNoBindPoint" value="false" refParamName="" useRefParam="false" />\n        <Vector3 name="bindPosOffset" x="0.000" y="1.000" z="0.000" refParamName="" useRefParam="false" />\n        <bool name="bIsBindPosYRelateBeHitHeight" value="false" refParamName="" useRefParam="false" />\n        <EulerAngle name="bindRotOffset" x="0.000" y="144.000" z="0.000" refParamName="" useRefParam="false" />\n        <Vector3 name="scaling" x="1.000" y="1.000" z="1.000" refParamName="" useRefParam="false" />\n        <bool name="useScalingInt" value="false" refParamName="" useRefParam="false" />\n        <Vector3i name="scalingInt" x="10000" y="10000" z="10000" refParamName="" useRefParam="false" />\n        <bool name="bUseRealScaling" value="false" refParamName="" useRefParam="false" />\n        <bool name="bOnlyScaleRoot" value="false" refParamName="" useRefParam="false" />\n        <bool name="bEnableOptCull" value="true" refParamName="" useRefParam="false" />\n        <bool name="bBullerPosDir" value="false" refParamName="" useRefParam="false" />\n        <bool name="bUseHeroLocalForward" value="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="lookTargetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false" />\n        <bool name="applyActionSpeedToParticle" value="true" refParamName="" useRefParam="false" />\n        <bool name="applyActionSpeedToAnimation" value="true" refParamName="" useRefParam="false" />\n        <int name="extend" value="10" refParamName="" useRefParam="false" />\n        <bool name="bOnlyFollowPos" value="false" refParamName="" useRefParam="false" />\n        <bool name="b1stTickParentRot" value="false" refParamName="" useRefParam="false" />\n        <bool name="bRotateFollowCamera" value="false" refParamName="" useRefParam="false" />\n        <bool name="bRandomRotation" value="false" refParamName="" useRefParam="false" />\n        <EulerAngle name="randRotBegin" x="0.000" y="0.000" z="0.000" refParamName="" useRefParam="false" />\n        <EulerAngle name="randRotEnd" x="0.000" y="0.000" z="0.000" refParamName="" useRefParam="false" />\n        <bool name="bUseTargetSkinEffect" value="false" refParamName="" useRefParam="false" />\n        <bool name="bBulletPos" value="false" refParamName="" useRefParam="false" />\n        <bool name="bBulletDir" value="false" refParamName="" useRefParam="false" />\n        <int name="particleScaleGrow" value="0" refParamName="" useRefParam="false" />\n        <Enum name="ReplacementUsage" value="0" EnumValue="无" refParamName="" useRefParam="false" />\n        <Enum name="ReplacementSubUsage" value="0" EnumValue="无" refParamName="" useRefParam="false" />\n        <bool name="bNoDynamicLod" value="false" refParamName="" useRefParam="false" />\n        <bool name="bMeshResouce" value="false" refParamName="" useRefParam="false" />\n        <bool name="bAllowEmptyEffect" value="false" refParamName="" useRefParam="false" />\n        <bool name="bActionCtrlObjs" value="false" refParamName="" useRefParam="false" />\n        <bool name="bInvisibleSelf" value="false" refParamName="" useRefParam="false" />\n        <bool name="bInvisibleEnemy" value="false" refParamName="" useRefParam="false" />\n        <bool name="bInvisibleTeamNotSelf" value="false" refParamName="" useRefParam="false" />\n        <bool name="bReverseXWhenCameraMirro" value="false" refParamName="" useRefParam="false" />\n        <bool name="bNewbieCombatSkillGuideOnly" value="false" refParamName="" useRefParam="false" />\n        <bool name="bUseMasterSkinId" value="false" refParamName="" useRefParam="false" />\n        <bool name="bForceIngoreCull" value="false" refParamName="" useRefParam="false" />\n        <bool name="bRevertZIn5v5" value="false" refParamName="" useRefParam="false" />\n        <bool name="bAttachToParentWhenBindPointNameIsNull" value="false" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    <Track trackName="TriggerParticleTick0" eventType="TriggerParticleTick" guid="4588cb6b-4fd9-4a02-b9b3-a0e2ed267bb9" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Event eventName="TriggerParticleTick" time="0.000" isDuration="false" guid="8fd40ec9-c7f5-43b0-b971-e72005ae9708">\n        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />\n        <bool name="bForceShowParticle" value="false" refParamName="" useRefParam="false" />\n        <uint name="RefLiteBulletID" value="0" refParamName="" useRefParam="false" />\n        <bool name="bDonotAttackToMesh" value="false" refParamName="" useRefParam="false" />\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false" />\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/131_LiBai/13118/libai_hurt_01" refParamName="" useRefParam="false" />\n        <String name="resourceName2" value="" refParamName="" useRefParam="false" />\n        <String name="resourceName3" value="" refParamName="" useRefParam="false" />\n        <int name="resConfigId1" value="0" refParamName="" useRefParam="false" />\n        <int name="resConfigId2" value="0" refParamName="" useRefParam="false" />\n        <int name="resConfigId3" value="0" refParamName="" useRefParam="false" />\n        <float name="lifeTime" value="1.000" refParamName="" useRefParam="false" />\n        <String name="bindPointName" value="" refParamName="" useRefParam="false" />\n        <bool name="dontShowIfNoBindPoint" value="false" refParamName="" useRefParam="false" />\n        <Vector3 name="bindPosOffset" x="0.000" y="1.000" z="0.000" refParamName="" useRefParam="false" />\n        <bool name="bIsBindPosYRelateBeHitHeight" value="false" refParamName="" useRefParam="false" />\n        <EulerAngle name="bindRotOffset" x="0.000" y="216.000" z="0.000" refParamName="" useRefParam="false" />\n        <Vector3 name="scaling" x="1.000" y="1.000" z="1.000" refParamName="" useRefParam="false" />\n        <bool name="useScalingInt" value="false" refParamName="" useRefParam="false" />\n        <Vector3i name="scalingInt" x="10000" y="10000" z="10000" refParamName="" useRefParam="false" />\n        <bool name="bUseRealScaling" value="false" refParamName="" useRefParam="false" />\n        <bool name="bOnlyScaleRoot" value="false" refParamName="" useRefParam="false" />\n        <bool name="bEnableOptCull" value="true" refParamName="" useRefParam="false" />\n        <bool name="bBullerPosDir" value="false" refParamName="" useRefParam="false" />\n        <bool name="bUseHeroLocalForward" value="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="lookTargetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false" />\n        <bool name="applyActionSpeedToParticle" value="true" refParamName="" useRefParam="false" />\n        <bool name="applyActionSpeedToAnimation" value="true" refParamName="" useRefParam="false" />\n        <int name="extend" value="10" refParamName="" useRefParam="false" />\n        <bool name="bOnlyFollowPos" value="false" refParamName="" useRefParam="false" />\n        <bool name="b1stTickParentRot" value="false" refParamName="" useRefParam="false" />\n        <bool name="bRotateFollowCamera" value="false" refParamName="" useRefParam="false" />\n        <bool name="bRandomRotation" value="false" refParamName="" useRefParam="false" />\n        <EulerAngle name="randRotBegin" x="0.000" y="0.000" z="0.000" refParamName="" useRefParam="false" />\n        <EulerAngle name="randRotEnd" x="0.000" y="0.000" z="0.000" refParamName="" useRefParam="false" />\n        <bool name="bUseTargetSkinEffect" value="false" refParamName="" useRefParam="false" />\n        <bool name="bBulletPos" value="false" refParamName="" useRefParam="false" />\n        <bool name="bBulletDir" value="false" refParamName="" useRefParam="false" />\n        <int name="particleScaleGrow" value="0" refParamName="" useRefParam="false" />\n        <Enum name="ReplacementUsage" value="0" EnumValue="无" refParamName="" useRefParam="false" />\n        <Enum name="ReplacementSubUsage" value="0" EnumValue="无" refParamName="" useRefParam="false" />\n        <bool name="bNoDynamicLod" value="false" refParamName="" useRefParam="false" />\n        <bool name="bMeshResouce" value="false" refParamName="" useRefParam="false" />\n        <bool name="bAllowEmptyEffect" value="false" refParamName="" useRefParam="false" />\n        <bool name="bActionCtrlObjs" value="false" refParamName="" useRefParam="false" />\n        <bool name="bInvisibleSelf" value="false" refParamName="" useRefParam="false" />\n        <bool name="bInvisibleEnemy" value="false" refParamName="" useRefParam="false" />\n        <bool name="bInvisibleTeamNotSelf" value="false" refParamName="" useRefParam="false" />\n        <bool name="bReverseXWhenCameraMirro" value="false" refParamName="" useRefParam="false" />\n        <bool name="bNewbieCombatSkillGuideOnly" value="false" refParamName="" useRefParam="false" />\n        <bool name="bUseMasterSkinId" value="false" refParamName="" useRefParam="false" />\n        <bool name="bForceIngoreCull" value="false" refParamName="" useRefParam="false" />\n        <bool name="bRevertZIn5v5" value="false" refParamName="" useRefParam="false" />\n        <bool name="bAttachToParentWhenBindPointNameIsNull" value="false" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    <Track trackName="TriggerParticleTick0" eventType="TriggerParticleTick" guid="ce4e2880-efd8-44bb-8336-b80015eaaa5c" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Event eventName="TriggerParticleTick" time="0.000" isDuration="false" guid="84cce2f0-b828-4204-b690-cd992b3acf57">\n        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />\n        <bool name="bForceShowParticle" value="false" refParamName="" useRefParam="false" />\n        <uint name="RefLiteBulletID" value="0" refParamName="" useRefParam="false" />\n        <bool name="bDonotAttackToMesh" value="false" refParamName="" useRefParam="false" />\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false" />\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/131_LiBai/13118/libai_hurt_01" refParamName="" useRefParam="false" />\n        <String name="resourceName2" value="" refParamName="" useRefParam="false" />\n        <String name="resourceName3" value="" refParamName="" useRefParam="false" />\n        <int name="resConfigId1" value="0" refParamName="" useRefParam="false" />\n        <int name="resConfigId2" value="0" refParamName="" useRefParam="false" />\n        <int name="resConfigId3" value="0" refParamName="" useRefParam="false" />\n        <float name="lifeTime" value="1.000" refParamName="" useRefParam="false" />\n        <String name="bindPointName" value="" refParamName="" useRefParam="false" />\n        <bool name="dontShowIfNoBindPoint" value="false" refParamName="" useRefParam="false" />\n        <Vector3 name="bindPosOffset" x="0.000" y="1.000" z="0.000" refParamName="" useRefParam="false" />\n        <bool name="bIsBindPosYRelateBeHitHeight" value="false" refParamName="" useRefParam="false" />\n        <EulerAngle name="bindRotOffset" x="0.000" y="288.000" z="0.000" refParamName="" useRefParam="false" />\n        <Vector3 name="scaling" x="1.000" y="1.000" z="1.000" refParamName="" useRefParam="false" />\n        <bool name="useScalingInt" value="false" refParamName="" useRefParam="false" />\n        <Vector3i name="scalingInt" x="10000" y="10000" z="10000" refParamName="" useRefParam="false" />\n        <bool name="bUseRealScaling" value="false" refParamName="" useRefParam="false" />\n        <bool name="bOnlyScaleRoot" value="false" refParamName="" useRefParam="false" />\n        <bool name="bEnableOptCull" value="true" refParamName="" useRefParam="false" />\n        <bool name="bBullerPosDir" value="false" refParamName="" useRefParam="false" />\n        <bool name="bUseHeroLocalForward" value="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="lookTargetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false" />\n        <bool name="applyActionSpeedToParticle" value="true" refParamName="" useRefParam="false" />\n        <bool name="applyActionSpeedToAnimation" value="true" refParamName="" useRefParam="false" />\n        <int name="extend" value="10" refParamName="" useRefParam="false" />\n        <bool name="bOnlyFollowPos" value="false" refParamName="" useRefParam="false" />\n        <bool name="b1stTickParentRot" value="false" refParamName="" useRefParam="false" />\n        <bool name="bRotateFollowCamera" value="false" refParamName="" useRefParam="false" />\n        <bool name="bRandomRotation" value="false" refParamName="" useRefParam="false" />\n        <EulerAngle name="randRotBegin" x="0.000" y="0.000" z="0.000" refParamName="" useRefParam="false" />\n        <EulerAngle name="randRotEnd" x="0.000" y="0.000" z="0.000" refParamName="" useRefParam="false" />\n        <bool name="bUseTargetSkinEffect" value="false" refParamName="" useRefParam="false" />\n        <bool name="bBulletPos" value="false" refParamName="" useRefParam="false" />\n        <bool name="bBulletDir" value="false" refParamName="" useRefParam="false" />\n        <int name="particleScaleGrow" value="0" refParamName="" useRefParam="false" />\n        <Enum name="ReplacementUsage" value="0" EnumValue="无" refParamName="" useRefParam="false" />\n        <Enum name="ReplacementSubUsage" value="0" EnumValue="无" refParamName="" useRefParam="false" />\n        <bool name="bNoDynamicLod" value="false" refParamName="" useRefParam="false" />\n        <bool name="bMeshResouce" value="false" refParamName="" useRefParam="false" />\n        <bool name="bAllowEmptyEffect" value="false" refParamName="" useRefParam="false" />\n        <bool name="bActionCtrlObjs" value="false" refParamName="" useRefParam="false" />\n        <bool name="bInvisibleSelf" value="false" refParamName="" useRefParam="false" />\n        <bool name="bInvisibleEnemy" value="false" refParamName="" useRefParam="false" />\n        <bool name="bInvisibleTeamNotSelf" value="false" refParamName="" useRefParam="false" />\n        <bool name="bReverseXWhenCameraMirro" value="false" refParamName="" useRefParam="false" />\n        <bool name="bNewbieCombatSkillGuideOnly" value="false" refParamName="" useRefParam="false" />\n        <bool name="bUseMasterSkinId" value="false" refParamName="" useRefParam="false" />\n        <bool name="bForceIngoreCull" value="false" refParamName="" useRefParam="false" />\n        <bool name="bRevertZIn5v5" value="false" refParamName="" useRefParam="false" />\n        <bool name="bAttachToParentWhenBindPointNameIsNull" value="false" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n', 'U1B1.xml': '    <Track trackName="TriggerParticle0" eventType="TriggerParticle" guid="d030aa1f-2751-4643-9569-f69e0a5a0674" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Event eventName="TriggerParticle" time="0.000" length="2.000" isDuration="true" guid="5df13e11-68d1-498b-b96b-1f157a7ccdca">\n        <TemplateObject name="targetId" objectName="None" id="-1" isTemp="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="objectSpaceId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/131_LiBai/13118/LiBai_attack01_spell03c" refParamName="" useRefParam="false" />\n        <Vector3i name="scalingInt" x="10000" y="10000" z="10000" refParamName="" useRefParam="false" />\n        <String name="syncAnimationName" value="" refParamName="" useRefParam="false" />\n        <String name="customTagName" value="" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    <Track trackName="TriggerParticle0" eventType="TriggerParticle" guid="63b50283-8e9c-40de-9157-ac0279fff182" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Event eventName="TriggerParticle" time="0.000" length="2.000" isDuration="true" guid="21cca53d-9e9a-41e5-8251-c98111ba3ea3">\n        <TemplateObject name="targetId" objectName="None" id="-1" isTemp="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="objectSpaceId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/131_LiBai/13118/LiBai_attack06_spell03c" refParamName="" useRefParam="false" />\n        <Vector3i name="scalingInt" x="10000" y="10000" z="10000" refParamName="" useRefParam="false" />\n        <String name="syncAnimationName" value="" refParamName="" useRefParam="false" />\n        <String name="customTagName" value="" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n'}

def insert_text(file_path, new_text):
    with open(file_path, 'r', encoding='utf-8') as f: content = f.read()
    pattern = '(</Track>\\s*)(\\s*</Action>)'
    new_content, count = re.subn(pattern, '\\1' + new_text + '\\2', content, count=1)
    if count > 0:
        with open(file_path, 'w', encoding='utf-8') as f: f.write(new_content)
        print
    else: print
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for target_file, new_track in targets.items():
        file_path = os.path.join(dir_path, target_file)
        if os.path.exists(file_path): insert_text(file_path, new_track)
        else: print
dir_path = '132_MaKeBoLuo/skill'
image_folder = 'Tasks'
required_image = '13210'
guids = ['d692412c-a404-4786-bf7c-e776727418ee', '5797d451-1420-47ba-bbf1-25ba6fcbff3b', '5f05ee52-f084-4334-b710-8d9ca42e5eec', 'e5a09103-dc5f-4c4c-8b47-6fd6f42871ad', 'de1013df-2690-4ab3-907c-ffe449387b46', '059386f7-716f-40b7-a35b-b82b112d6ec6', 'aac205d6-202e-47d0-b2ff-62e077253759', '10c209fd-5625-45ba-9bed-949607ed9ec5', '07846138-c54c-4185-8942-3706f3f27fed', 'e2fd8919-1928-4e56-8591-5fbea124d3a5', '7d02fc49-3e77-44ba-838a-c601631ba8a2', '23416e97-9165-4795-aa98-913d39ed6894', '76d232da-e25d-4751-8157-1752e13c6943', '3895efef-b978-4b45-8580-34c3f9d28449', '0bd3d746-6014-4c69-9ce8-76e652471b67']
patterns = [('<SkinOrAvatarList id="13200" />', '<SkinOrAvatarList id="13210" />'), ('"skinId" value="13200"', '"skinId" value="13210"')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in patterns: modified = re.sub(find_pat, rep_pat, modified)
                    content = content.replace(match, modified)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '132_MaKeBoLuo/skill'
target_files = ['S12B0.xml', 'S11B0.xml', 'S1B0.xml', 'S1B1.xml', 'S1E1.xml']
image_folder = 'Tasks'
required_image = '13210'
guids = ['63c1a433-52d7-471b-a1c6-1ceed8011ccb', 'b2c54baf-3393-4573-9502-6dfdf45556ff', 'b13ca110-6c0b-4106-b35f-7091e7268b46', '91aaf49d-c92c-4481-9957-e3b0448f1479', 'a66c0c5d-659b-4258-b6f7-6630f5046041', 'd1939f1f-84aa-46f2-9322-abcc2231ad1a']
patterns = [('<String name="resourceName" value="prefab_skill_effects/hero_skill_effects/132_MaKeBoLuo/13210/Makeboluo_spell01_attack_02" refParamName="" useRefParam="false" />', '<String name="resourceName" value="Prefab_Skill_Effects/Hero_Skill_Effects/132_MaKeBoLuo/13210/Makeboluo_spell01_attack_01_1" refParamName="" useRefParam="false" />\n        <String name="resourceName2" value="Prefab_Skill_Effects/Hero_Skill_Effects/132_MaKeBoLuo/13210/Makeboluo_spell01_attack_02_1" refParamName="" useRefParam="false" />\n        <String name="resourceName3" value="Prefab_Skill_Effects/Hero_Skill_Effects/132_MaKeBoLuo/13210/Makeboluo_spell01_attack_03_1" refParamName="" useRefParam="false" />'), ('<String name="resourceName" value="prefab_skill_effects/hero_skill_effects/132_MaKeBoLuo/13210/Makeboluo_spell01_attack_01" refParamName="" useRefParam="false" />', '<String name="resourceName" value="Prefab_Skill_Effects/Hero_Skill_Effects/132_MaKeBoLuo/13210/Makeboluo_spell01_attack_01" refParamName="" useRefParam="false" />\n        <String name="resourceName2" value="Prefab_Skill_Effects/Hero_Skill_Effects/132_MaKeBoLuo/13210/Makeboluo_spell01_attack_02" refParamName="" useRefParam="false" />\n        <String name="resourceName3" value="Prefab_Skill_Effects/Hero_Skill_Effects/132_MaKeBoLuo/13210/Makeboluo_spell01_attack_03" refParamName="" useRefParam="false" />'), ('<String name="resourceName" value="prefab_skill_effects/hero_skill_effects/132_MaKeBoLuo/13210/Makeboluo_hurt_01" refParamName="" useRefParam="false" />', '<String name="resourceName" value="Prefab_Skill_Effects/Hero_Skill_Effects/132_MaKeBoLuo/13210/Makeboluo_spell01_hurt_01" refParamName="" useRefParam="false" />\n        <String name="resourceName2" value="Prefab_Skill_Effects/Hero_Skill_Effects/132_MaKeBoLuo/13210/Makeboluo_spell01_hurt_02" refParamName="" useRefParam="false" />\n        <String name="resourceName3" value="Prefab_Skill_Effects/Hero_Skill_Effects/132_MaKeBoLuo/13210/Makeboluo_spell01_hurt_03" refParamName="" useRefParam="false" />'), ('<String name="resourceName" value="prefab_skill_effects/hero_skill_effects/132_MaKeBoLuo/13210/Makeboluo_spell01_bullet_01" refParamName="" useRefParam="false" />', '<String name="resourceName" value="Prefab_Skill_Effects/Hero_Skill_Effects/132_MaKeBoLuo/13210/Makeboluo_spell01_bullet_01" refParamName="" useRefParam="false" />\n        <String name="resourceName2" value="Prefab_Skill_Effects/Hero_Skill_Effects/132_MaKeBoLuo/13210/Makeboluo_spell01_bullet_02" refParamName="" useRefParam="false" />\n        <String name="resourceName3" value="Prefab_Skill_Effects/Hero_Skill_Effects/132_MaKeBoLuo/13210/Makeboluo_spell01_bullet_03" refParamName="" useRefParam="false" />')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            if file not in target_files: continue
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1', errors='ignore') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in patterns:
                        if find_pat in modified:
                            print
                            modified = modified.replace(find_pat, rep_pat)
                    content = content.replace(match, modified)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '132_MaKeBoLuo/skill'
target_files = ['S1B1.xml']
image_folder = 'Tasks'
required_image = '13213'
guids = ['d1939f1f-84aa-46f2-9322-abcc2231ad1a']
patterns = [('<String name="resourceName" value="prefab_skill_effects/hero_skill_effects/132_MaKeBoLuo/13213/Makeboluo_spell01_bullet_01" refParamName="" useRefParam="false" />', '<String name="resourceName" value="prefab_skill_effects/hero_skill_effects/132_MaKeBoLuo/13213/Makeboluo_attack_spell01a" refParamName="" useRefParam="false" />\n        <String name="resourceName2" value="prefab_skill_effects/hero_skill_effects/132_MaKeBoLuo/13213/Makeboluo_attack_spell01g" refParamName="" useRefParam="false" />\n        <String name="resourceName3" value="prefab_skill_effects/hero_skill_effects/132_MaKeBoLuo/13213/Makeboluo_attack_spell01h" refParamName="" useRefParam="false" />')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            if file not in target_files: continue
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1', errors='ignore') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in patterns:
                        if find_pat in modified:
                            print
                            modified = modified.replace(find_pat, rep_pat)
                    content = content.replace(match, modified)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
image_folder = 'Tasks'
config = {('11107',): {'replace': [('prefab_skill_effects/hero_skill_effects/T3_Sunshuangxiang_skill_01_attack_01', 'prefab_skill_effects/hero_skill_effects/11107/T3_Sunshuangxiang_skill_01_attack_01'), ('<String name="clipName" value="', '<String name="clipName" value="11107/'), ('<String name="clipName" value="11107/Dead"', '<String name="clipName" value="Dead"'), ('System.String">Atk', 'System.String">11107/Atk'), ('System.String">Spell1', 'System.String">11107/Spell1'), ('System.String">Spell2', 'System.String">11107/Spell2'), ('System.String">Spell3', 'System.String">11107/Spell3'), ('System.String">Spell2_1', 'System.String">11107/Spell2_1'), ('System.String">Spell3_1', 'System.String">11107/Spell3_1')]}, ('11113',): {'replace': [('prefab_skill_effects/hero_skill_effects/T3_Sunshuangxiang_skill_01_attack_01', 'prefab_skill_effects/hero_skill_effects/11113/T3_Sunshuangxiang_skill_01_attack_01')]}, ('11620',): {'replace': [('_Skin20', '_Skin20_AW5'), ('11620_3', '11620_5')], 'track': {'Ages/CommonActions/commonresource': {'DaofengSprint.xml': '    <Track trackName="PlayAnimDuration0" eventType="PlayAnimDuration" guid="bc64a85a-d27c-498d-953d-1b3a3d8b573d" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Event eventName="PlayAnimDuration" time="0.000" length="1.000" isDuration="true" guid="bbcd208a-f482-45fb-99cd-7cdf7c7f26aa">\n        <TemplateObject name="targetId" objectName="target" id="1" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="clipName" value="11620/Awaken/Dance16_Sprint_end" refParamName="" useRefParam="false"/>\n        <float name="crossFadeTime" value="0.133" refParamName="" useRefParam="false"/>\n        <float name="endTime" value="999999.000" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="11600"/>\n    </Track>\n'}}}, ('12313',): {'track': {'S1E71.xml': '     <Track trackName="TriggerParticle1" eventType="TriggerParticle" guid="1f6027c9-183c-4079-8675-a3357b29aad3" enabled="true" useRefParam="false" refParamName="" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Event eventName="TriggerParticle" time="0.000" length="8.000" isDuration="true" guid="090b3fbc-2135-45dc-8258-81bf479b3ae2">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="objectSpaceId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/123_lvbu/12313/lvbu_buff03_spell02" refParamName="" useRefParam="false" />\n        <String name="resourceName3" value="prefab_skill_effects/hero_skill_effects/123_lvbu/12313/lvbu_buff03_spell02_A" refParamName="" useRefParam="false" />\n        <String name="resourceName2" value="prefab_skill_effects/hero_skill_effects/123_lvbu/12313/lvbu_buff03_spell02_B" refParamName="" useRefParam="false" />\n        <Vector3 name="bindPosOffset" x="0.000" y="1.150" z="0.000" refParamName="" useRefParam="false" />\n        <Vector3i name="scalingInt" x="10000" y="10000" z="10000" refParamName="" useRefParam="false" />\n        <String name="syncAnimationName" value="" refParamName="" useRefParam="false" />\n        <bool name="bReverseXWhenCameraMirror" value="true" refParamName="" useRefParam="false" />\n        <String name="customTagName" value="" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="12300" />\n    </Track>\n', 'U1.xml': '     <Track trackName="SimpleSpawnBuffTick0" eventType="SimpleSpawnBuffTick" guid="a67bf4de-d789-4497-a54b-1c44ee6d5b19" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Event eventName="SimpleSpawnBuffTick" time="0.000" isDuration="false" guid="b1ed912c-fee1-40f4-a46f-3cebb335b9b7">\n        <TemplateObject name="originatorId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <Array name="buffIds" refParamName="" useRefParam="false" type="int">\n          <int value="123801" />\n        </Array>\n        <int name="buffLayer" value="1" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="12300" />\n    </Track>\n    <Track trackName="PlayAnimDuration0" eventType="PlayAnimDuration" guid="02b5974f-dc0c-4dc4-85c9-46759918045e" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Event eventName="PlayAnimDuration" time="0.000" length="1.800" isDuration="true" guid="065b8db5-0785-4e47-93da-47feb20294f5">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="clipName" value="Spell3_1" refParamName="" useRefParam="false" />\n        <int name="layer" value="3" refParamName="" useRefParam="false" />\n        <float name="crossFadeTime" value="0.100" refParamName="" useRefParam="false" />\n        <bool name="bUseFadeOutTime" value="true" refParamName="" useRefParam="false" />\n        <float name="fadeOutTime" value="0.200" refParamName="" useRefParam="false" />\n        <float name="endTime" value="9999.000" refParamName="" useRefParam="false" />\n        <bool name="alwaysAnimate" value="true" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="12300" />\n    </Track>\n    <Track trackName="PlayAnimDuration0" eventType="PlayAnimDuration" guid="51bb0d97-ac7f-4fb1-9142-7142c18bfb32" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Event eventName="PlayAnimDuration" time="0.000" length="1.800" isDuration="true" guid="89faa884-12f2-44bd-86e1-03bc1087a363">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="clipName" value="Spell3_3" refParamName="" useRefParam="false" />\n        <int name="layer" value="3" refParamName="" useRefParam="false" />\n        <float name="crossFadeTime" value="0.100" refParamName="" useRefParam="false" />\n        <bool name="bUseFadeOutTime" value="true" refParamName="" useRefParam="false" />\n        <float name="fadeOutTime" value="0.200" refParamName="" useRefParam="false" />\n        <float name="endTime" value="9999.000" refParamName="" useRefParam="false" />\n        <bool name="alwaysAnimate" value="true" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="12300" />\n    </Track>\n       <Track trackName="BattleUIAnimationDuration1" eventType="BattleUIAnimationDuration" guid="a2244bb8-9ed5-4c62-ac6a-b74c8f33dbeb" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Event eventName="BattleUIAnimationDuration" time="0.000" length="1.200" isDuration="true" guid="2e3f702c-d24b-47df-9db7-0842acdf7106">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="skinTargetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="prefab" value="prefab_skill_effects/hero_skill_effects/123_lvbu/12313/LvBu_Buff05_spell03" refParamName="" useRefParam="false" />\n        <String name="prefab2" value="prefab_skill_effects/hero_skill_effects/123_lvbu/12313/LvBu_Buff05_spell03_A" refParamName="" useRefParam="false" />\n        <String name="animName" value="" refParamName="" useRefParam="false" />\n        <bool name="bWatchClose" value="true" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="12300" />\n    </Track>\n'}}, ('12304',): {'replace': [('<String name="clipName" value="', '<String name="clipName" value="12304/'), ('<String name="clipName" value="12304/Stun"', '<String name="clipName" value="Stun"'), ('<String name="clipName" value="12304/Dead"', '<String name="clipName" value="Dead"'), ('System.String">Atk', 'System.String">12304/Atk'), ('System.String">Spell1', 'System.String">12304/Spell1'), ('System.String">Spell2', 'System.String">12304/Spell2'), ('System.String">Spell3', 'System.String">12304/Spell3')]}, ('12806',): {'replace': [('<String name="clipName" value="', '<String name="clipName" value="12806/'), ('<String name="clipName" value="12806/Hit"', '<String name="clipName" value="Hit"'), ('<String name="clipName" value="12806/Dead"', '<String name="clipName" value="Dead"'), ('System.String">Atk', 'System.String">12806/Atk'), ('System.String">Spell1_1', 'System.String">12806/Spell1_1'), ('System.String">Spell1_2', 'System.String">12806/Spell1_2'), ('System.String">Spell1_3', 'System.String">12806/Spell1_3'), ('System.String">Stun', 'System.String">12806/Stun'), ('System.String">Spell2', 'System.String">12806/Spell2'), ('System.String">Spell3', 'System.String">12806/Spell3')]}, ('13015',): {'replace': [('skinId" value="13014', 'skinId" value="13000')]}, ('13118',): {'replace': [('prefab_skill_effects/hero_skill_effects/Libai_attack_spell02', 'prefab_skill_effects/hero_skill_effects/131_libai/13118/Libai_attack_spell02')]}, ('13213',): {'track': {'S1B1.xml': '     <Track trackName="TriggerParticle6" eventType="TriggerParticle" guid="d1939f1f-84aa-46f2-9322-abcc2231ad1a" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n <Event eventName="TriggerParticle" time="0.000" length="0.700" isDuration="true" guid="96e06b7d-dec5-4a7e-8ca2-62f1f2f58e91">\n <TemplateObject name="targetId" objectName="bullet" id="2" isTemp="true" refParamName="" useRefParam="false" />\n <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/132_MaKeBoLuo/13213/Makeboluo_attack_spell01a.prefab" refParamName="" useRefParam="false" />\n <String name="resourceName2" value="prefab_skill_effects/hero_skill_effects/132_MaKeBoLuo/13213/Makeboluo_attack_spell01g.prefab" refParamName="" useRefParam="false" />\n <String name="resourceName3" value="prefab_skill_effects/hero_skill_effects/132_MaKeBoLuo/13213/Makeboluo_attack_spell01h.prefab" refParamName="" useRefParam="false" />\n <Vector3i name="scalingInt" x="10000" y="10000" z="10000" refParamName="" useRefParam="false" />\n <String name="syncAnimationName" value="" refParamName="" useRefParam="false" />\n <String name="customTagName" value="" refParamName="" useRefParam="false" />\n </Event>\n <SkinOrAvatarList id="13200" />\n </Track>\n'}}, ('13215',): {'replace': [('prefab_skill_effects/hero_skill_effects/132_MaKeBoLuo/13215/13216_MaKeBoLuoB.prefab', 'prefab_skill_effects/hero_skill_effects/132_MaKeBoLuo/13215/13216_MaKeBoLuoB_HD')], 'folders': {'Ages/CommonActions/commonresource': [('prefab_skill_effects/hero_skill_effects/132_makeboluo/huijidi_dead', 'prefab_skill_effects/hero_skill_effects/132_makeboluo/13215/huijidi_dead'), ('prefab_skill_effects/hero_skill_effects/132_makeboluo/huijidi_dead_fire', 'prefab_skill_effects/hero_skill_effects/132_makeboluo/13215/huijidi_dead_fire')]}}, ('11123',): {'track': {'Ages/CommonActions/commonresource': {'Back.xml': '    <Track trackName="TriggerParticleTick0" eventType="TriggerParticleTick" guid="32efafdd-9e25-403d-b6cb-312f53d1015d" enabled="true" useRefParam="false" refParamName="" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="b5c47270-93e1-4271-a105-fac7b3573de2">\n        <TemplateObject name="targetId" objectName="None" id="-1" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="born_back_reborn/huijidi_01" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/111_sunshangxiang/11123/huijidi_01" refParamName="" useRefParam="false"/>\n        <float name="lifeTime" value="5.000" refParamName="" useRefParam="false"/>\n        <Vector3i name="scalingInt" x="10000" y="10000" z="10000" refParamName="" useRefParam="false"/>\n        <bool name="bUseHeroLocalForward" value="true" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="11100"/>\n    </Track>\n    <Track trackName="TriggerParticle0" eventType="TriggerParticle" guid="97e5b1d4-41f5-454b-a880-11e09cab3a5f" enabled="true" useRefParam="false" refParamName="" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="54e3e056-cf6f-4e43-bb57-36d3c0c71f65">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="prefab_skill_effects/tongyong_effects/tongyong_hurt/born_back_reborn/huicheng_tongyong_01" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/111_sunshangxiang/11123/huicheng_tongyong_01" refParamName="" useRefParam="false"/>\n        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>\n        <Vector3i name="scalingInt" x="10000" y="10000" z="10000" refParamName="" useRefParam="false"/>\n        <bool name="bEnableOptCull" value="false" refParamName="" useRefParam="false"/>\n        <bool name="bTrailProtect" value="true" refParamName="" useRefParam="false"/>\n        <String name="syncAnimationName" value="" refParamName="" useRefParam="false"/>\n        <bool name="bApplySpecialEffect" value="true" refParamName="" useRefParam="false"/>\n        <bool name="bOnlySetAlpha" value="true" refParamName="" useRefParam="false"/>\n        <String name="customTagName" value="" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="11100"/>\n    </Track>\n'}}}, ('13602',): {'replace': [('_Skin2', '')]}, ('59901',): {'track': {'Back.xml': '     <Track trackName="SetAnimationParamsTick0" eventType="SetAnimationParamsTick" guid="c2e40485-fa44-4c14-a09b-1d2e010bce50" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Event eventName="SetAnimationParamsTick" time="0.000" isDuration="false" guid="d376c3bc-4c1d-4c28-8198-cfe33a7f29d2">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <Array name="boolNames" refParamName="" useRefParam="false" type="String">\n          <String value="Spell1_1_Start" />\n        </Array>\n        <Array name="boolValues" refParamName="" useRefParam="false" type="bool">\n          <bool value="true" />\n        </Array>\n      </Event>\n      <SkinOrAvatarList id="59900" />\n    </Track>\n    <Track trackName="SetAnimationParamsTick0" eventType="SetAnimationParamsTick" guid="1f2d81a7-47bc-4ba1-8ea4-3f8d6631872c" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Event eventName="SetAnimationParamsTick" time="0.066" isDuration="false" guid="67735e55-debf-43ab-9854-0f65154bf4f8">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <Array name="boolNames" refParamName="" useRefParam="false" type="String">\n          <String value="Spell1_1_Start" />\n        </Array>\n        <Array name="boolValues" refParamName="" useRefParam="false" type="bool">\n          <bool value="false" />\n        </Array>\n      </Event>\n      <SkinOrAvatarList id="59900" />\n    </Track>\n    <Track trackName="PlayAnimDuration0" eventType="PlayAnimDuration" guid="f367f53c-2614-4451-8662-1d6c9abf8d19" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" OrConditions="true" SkinAvatarFilterType="9">\n      <Event eventName="PlayAnimDuration" time="0.000" length="1.000" isDuration="true" guid="96b1fc43-7446-4e66-ac22-d6617f0c1dde">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="clipName" value="Spell1_11" refParamName="" useRefParam="false" />\n        <int name="layer" value="3" refParamName="" useRefParam="false" />\n        <float name="endTime" value="999999.000" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="59900" />\n    </Track>\n', 'S1.xml': '     <Track trackName="SpawnBulletTick0" eventType="SpawnBulletTick" guid="82100141-8ca0-46c5-b959-23564e8f5a65" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="false" SkinAvatarFilterType="11">\n<Event eventName="SpawnBulletTick" time="0.000" isDuration="false" guid="a9e02aa3-648e-4c24-8147-a6076fac66fe">\n<TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n<String name="ActionName" value="Prefab_Characters/Prefab_Hero/599_LvMeng/skill/Back" refParamName="" useRefParam="false" />\n<int name="bulletTypeId" value="5991" refParamName="" useRefParam="false" />\n</Event>\n<SkinOrAvatarList id="59901" />\n</Track>\n'}, 'delete_track': {'Back.xml': '    <Track trackName="CheckSkinIdTick0" eventType="CheckSkinIdTick" guid="67205a0e-4d25-4f9e-b20f-aa62b811dcb6" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Event eventName="CheckSkinIdTick" time="0.000" isDuration="false" guid="563589a1-f905-4113-9aa9-737184151ad1">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <int name="skinId" value="52803" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    <Track trackName="52803" eventType="FilterTargetType" guid="69ab113f-aa7d-4b00-92e8-e0557fd40a63" enabled="false" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Event eventName="FilterTargetType" time="0.000" isDuration="false" guid="9208a245-2360-4b69-b87f-5b00af675371">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    <Track trackName="RemoveBuffTick0" eventType="RemoveBuffTick" guid="38991ccc-4b94-48d5-8cb5-a9480f11c4ba" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Condition id="0" guid="67205a0e-4d25-4f9e-b20f-aa62b811dcb6" status="true" />\n      <Event eventName="RemoveBuffTick" time="0.000" isDuration="false" guid="92bd5d3a-c8b4-4eaf-a80a-6ba71a6aad68">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <int name="buffId" value="599160" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    <Track trackName="下潜" eventType="FilterTargetDuration" guid="78d897c9-59d3-4214-8387-5f1c666256ef" enabled="false" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Condition id="0" guid="67205a0e-4d25-4f9e-b20f-aa62b811dcb6" status="true" />\n      <Event eventName="FilterTargetDuration" time="0.000" length="7.000" isDuration="true" guid="17695742-8a3f-415f-bdc5-23ba60d3c1a5">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    <Track trackName="CheckSkillCombineConditionDuration0" eventType="CheckSkillCombineConditionDuration" guid="298b3be9-236b-4ac3-bd33-ff9b544430b5" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Condition id="0" guid="67205a0e-4d25-4f9e-b20f-aa62b811dcb6" status="true" />\n      <Event eventName="CheckSkillCombineConditionDuration" time="0.000" length="7.000" isDuration="true" guid="5608b7e3-1d58-42e9-b778-c391548a0f37">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <int name="skillCombineId" value="599140" refParamName="" useRefParam="false" />\n        <Enum name="checkOPType" value="2" EnumValue="小等于" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    <Track trackName="StopTracks0" eventType="StopTracks" guid="b2c167b0-5a0c-467a-993a-2458285f2420" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" OrConditions="true">\n      <Condition id="4" guid="298b3be9-236b-4ac3-bd33-ff9b544430b5" status="true" />\n      <Condition id="0" guid="67205a0e-4d25-4f9e-b20f-aa62b811dcb6" status="false" />\n      <Event eventName="StopTracks" time="0.000" isDuration="false" guid="a72d087c-097b-465b-adb0-3b92765828a4">\n        <Array name="trackIds" refParamName="" useRefParam="false" type="TrackObject">\n          <TrackObject id="6" guid="dfa3c0fe-b5f1-42fc-8379-be8d362b3064" />\n        </Array>\n        <bool name="alsoStopNotStartedTrack" value="true" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    <Track trackName="SimpleSpawnBuffTick0" eventType="SimpleSpawnBuffTick" guid="dfa3c0fe-b5f1-42fc-8379-be8d362b3064" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="true" execOnActionCompleted="true">\n      <Event eventName="SimpleSpawnBuffTick" time="0.000" isDuration="false" guid="99dfbb63-dec3-4102-9f3b-1489ade1b75a">\n        <TemplateObject name="originatorId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <Array name="buffIds" refParamName="" useRefParam="false" type="int">\n          <int value="599160" />\n        </Array>\n      </Event>\n    </Track>\n    <Track trackName="SetAnimationParamsDuration0" eventType="SetAnimationParamsDuration" guid="e149012c-9794-4d8e-b1f2-f17900ae0e50" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Condition id="0" guid="67205a0e-4d25-4f9e-b20f-aa62b811dcb6" status="false" />\n      <Event eventName="SetAnimationParamsDuration" time="0.000" length="8.500" isDuration="true" guid="7c4e283d-f179-49da-9552-78ff0442519a">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <Array name="boolNames" refParamName="" useRefParam="false" type="String">\n          <String value="back" />\n        </Array>\n        <Array name="boolValues" refParamName="" useRefParam="false" type="bool">\n          <bool value="true" />\n        </Array>\n      </Event>\n    </Track>\n    <Track trackName="SetBehaviourModeTick0" eventType="SetBehaviourModeTick" guid="de661ae3-4d58-4c8d-8a40-6506462d7337" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Event eventName="SetBehaviourModeTick" time="0.000" isDuration="false" guid="138aa32c-3a66-4105-92bf-c051987a5307">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <bool name="clearMove" value="true" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    <Track trackName="ForbidAbilityDuration0" eventType="ForbidAbilityDuration" guid="ef67059b-1136-4e7e-93da-474d455e8826" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Event eventName="ForbidAbilityDuration" time="0.000" length="7.100" isDuration="true" guid="bc89267d-629a-4d1f-8652-c3f4121fde7b">\n        <TemplateObject name="attackerId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <bool name="abortFilterSkill0" value="true" refParamName="" useRefParam="false" />\n        <bool name="abortFilterSkill1" value="true" refParamName="" useRefParam="false" />\n        <bool name="abortFilterSkill2" value="true" refParamName="" useRefParam="false" />\n        <bool name="abortFilterSkill3" value="true" refParamName="" useRefParam="false" />\n        <bool name="abortFilterSkill5" value="true" refParamName="" useRefParam="false" />\n        <bool name="abortFilterSkill7" value="true" refParamName="" useRefParam="false" />\n        <bool name="abortFilterSkill9" value="true" refParamName="" useRefParam="false" />\n        <bool name="abortFilterSkill11" value="true" refParamName="" useRefParam="false" />\n        <bool name="abortFilterMove" value="true" refParamName="" useRefParam="false" />\n        <bool name="abortFilterDamage" value="true" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    <Track trackName="MoveCityDuration0" eventType="MoveCityDuration" guid="c7106037-35ac-4cd8-aa4d-d68a602ccace" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Event eventName="MoveCityDuration" time="7.000" length="0.200" isDuration="true" guid="c3a7e30e-e9a3-486f-aed3-b8e5538e691f">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    <Track trackName="TriggerParticleTick0" eventType="TriggerParticleTick" guid="ffbe1c6c-27c5-409e-884e-670de21a3299" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="bf7902cb-4dfc-471c-93ba-aa6d083c573b">\n        <TemplateObject name="targetId" objectName="None" id="-1" isTemp="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="objectSpaceId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="parentResourceName" value="born_back_reborn/huijidi_01" refParamName="" useRefParam="false" />\n        <String name="resourceName" value="" refParamName="strReturnCityFall" useRefParam="true" />\n        <float name="lifeTime" value="5.000" refParamName="" useRefParam="false" />\n        <Vector3i name="scalingInt" x="10000" y="10000" z="10000" refParamName="" useRefParam="false" />\n        <bool name="bUseHeroLocalForward" value="true" refParamName="" useRefParam="false" />\n        <Enum name="ReplacementUsage" value="1" EnumValue="回城特效" refParamName="" useRefParam="false" />\n        <Enum name="ReplacementSubUsage" value="1" EnumValue="回城落地特效" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    <Track trackName="TriggerParticle0" eventType="TriggerParticle" guid="8f6bdee6-db9a-4f18-a512-a2995b5e0763" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="dfa11b62-cead-40b7-94d9-778812d2cc19">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="objectSpaceId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="parentResourceName" value="prefab_skill_effects/tongyong_effects/tongyong_hurt/born_back_reborn/huicheng_tongyong_01" refParamName="" useRefParam="false" />\n        <String name="resourceName" value="" refParamName="strReturnCityEffectPath" useRefParam="true" />\n        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false" />\n        <Vector3i name="scalingInt" x="10000" y="10000" z="10000" refParamName="" useRefParam="false" />\n        <bool name="bEnableOptCull" value="false" refParamName="" useRefParam="false" />\n        <bool name="bTrailProtect" value="true" refParamName="" useRefParam="false" />\n        <Enum name="ReplacementUsage" value="1" EnumValue="回城特效" refParamName="" useRefParam="false" />\n        <String name="syncAnimationName" value="" refParamName="" useRefParam="false" />\n        <bool name="bApplySpecialEffect" value="true" refParamName="" useRefParam="false" />\n        <bool name="bOnlySetAlpha" value="true" refParamName="" useRefParam="false" />\n        <String name="customTagName" value="" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    <Track trackName="PlayAnimDuration0" eventType="PlayAnimDuration" guid="664523ad-bc5e-4796-94a7-003b758fb8c4" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Event eventName="PlayAnimDuration" time="0.000" length="7.000" isDuration="true" guid="8b14a80b-6d04-4ae9-8784-863bc934c40f">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="clipName" value="Home" refParamName="" useRefParam="false" />\n        <int name="layer" value="5" refParamName="" useRefParam="false" />\n        <bool name="bLoop" value="true" refParamName="" useRefParam="false" />\n        <bool name="alwaysAnimate" value="true" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    <Track trackName="PlayAnimationTick0" eventType="PlayAnimationTick" guid="f51150fb-c68a-4fa4-9845-7f67ba2d2e7f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="11">\n      <Event eventName="PlayAnimationTick" time="0.000" isDuration="false" guid="c133340d-59fc-4b44-abb6-13beaa79632a">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="clipName" value="Idle" refParamName="" useRefParam="false" />\n        <int name="layer" value="0" refParamName="" useRefParam="false" />\n        <bool name="loop" value="true" refParamName="" useRefParam="false" />\n        <bool name="alwaysAnimate" value="true" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="59901" />\n    </Track>\n    <Track trackName="PlayAnimationTick0" eventType="PlayAnimationTick" guid="4087ae7b-353c-4e28-9054-4d81a1ceed9b" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="true" execOnActionCompleted="false">\n      <Event eventName="PlayAnimationTick" time="0.000" isDuration="false" guid="6d8f5b7c-7f6d-4bf9-98fa-b3700f5e0091">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="clipName" value="Idle" refParamName="" useRefParam="false" />\n        <int name="layer" value="0" refParamName="" useRefParam="false" />\n        <bool name="loop" value="true" refParamName="" useRefParam="false" />\n        <bool name="alwaysAnimate" value="true" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    <Track trackName="MoveCityProcessBarDuration0" eventType="MoveCityProcessBarDuration" guid="00c4e0cd-601b-4cc1-85e0-5fc8f9a9d55d" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Event eventName="MoveCityProcessBarDuration" time="0.000" length="7.000" isDuration="true" guid="c4da8f13-580f-453a-83c3-707accf836c6">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    <Track trackName="PlayAnimDuration2" eventType="PlayAnimDuration" guid="972d1382-031a-4c10-8eeb-d10b3fc76f47" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Event eventName="PlayAnimDuration" time="7.000" length="1.500" isDuration="true" guid="effed80a-8f4a-4a81-8b50-79e6952e3836">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="clipName" value="Gohome" refParamName="" useRefParam="false" />\n        <int name="layer" value="5" refParamName="" useRefParam="false" />\n        <bool name="alwaysAnimate" value="true" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    <Track trackName="MiniMapMoveCityDuration0" eventType="MiniMapMoveCityDuration" guid="016b0c19-32d1-494b-b272-046bb17bb344" enabled="false" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" />\n    <Track trackName="SetPlayerEffectPathToRefParamsTick0" eventType="SetPlayerEffectPathToRefParamsTick" guid="17a4125e-5f1b-415d-ba65-d22ae3527e21" enabled="false" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" />\n    <Track trackName="TriggerParticle0" eventType="TriggerParticle" guid="a60cc25b-afc3-46eb-a613-4822e11c3d33" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="16cfca02-82ec-4fa2-adba-5500538d226e">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="objectSpaceId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="resourceName" value="" refParamName="PlayerEffectBackCityResPath" useRefParam="true" />\n        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false" />\n        <bool name="bEnableOptCull" value="false" refParamName="" useRefParam="false" />\n        <bool name="applyActionSpeedToParticle" value="false" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    <Track trackName="TriggerParticle0" eventType="TriggerParticle" guid="76da45d7-72da-4b81-8c36-9b6041726722" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="720f2be1-ac36-41a3-b519-7c970bfa6d10">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="objectSpaceId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="resourceName" value="" refParamName="PlayerEffectBackCityAdditionalResPath" useRefParam="true" />\n        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false" />\n        <bool name="bEnableOptCull" value="false" refParamName="" useRefParam="false" />\n        <bool name="applyActionSpeedToParticle" value="false" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    <Track trackName="PlaySoundTick0" eventType="PlaySoundTick" guid="4dece30d-b5fb-4cd8-bf41-be4155b93aea" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Event eventName="PlaySoundTick" time="0.000" isDuration="false" guid="0a5cca97-a737-47c5-8d19-682e8bd635f2">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="eventName" value="" refParamName="PlayerEffectBackCityStartSound" useRefParam="true" />\n      </Event>\n    </Track>\n    <Track trackName="PlaySoundTick1" eventType="PlaySoundTick" guid="e2e09676-2572-475b-9c24-24956cfa814a" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="true">\n      <Event eventName="PlaySoundTick" time="0.000" isDuration="false" guid="e955cce4-1322-4ff6-878a-e085531a6ad7">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="eventName" value="" refParamName="PlayerEffectBackCityEndSound" useRefParam="true" />\n      </Event>\n    </Track>\n    <Track trackName="SendGameEventTick0" eventType="SendGameEventTick" guid="bdc74548-8dd9-4461-bbe4-dd4242a69bbe" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Event eventName="SendGameEventTick" time="6.900" isDuration="false" guid="c447dfd4-b6be-4c97-b04e-72501953d1bf">\n        <Enum name="eventType" value="12" EnumValue="赛跑模式准备" refParamName="" useRefParam="false" />\n        <TemplateObject name="eventSrcId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    <Track trackName="ChangeShipModeParamTick0" eventType="ChangeShipModeParamTick" guid="767413b6-13e3-4af5-94b3-67a9d1f8707a" enabled="false" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" />\n    <Track trackName="SetBackForwardTick0" eventType="SetBackForwardTick" guid="2239f31c-a2ee-484b-9414-628246cd3237" enabled="false" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" />\n    <Track trackName="PlayActionSoundTick0" eventType="PlayActionSoundTick" guid="03476cc1-eb8f-4641-90b1-4029a8f1f0c1" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Event eventName="PlayActionSoundTick" time="0.012" isDuration="false" guid="c3006d61-322e-469d-b411-76c79be2f4e4">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <Enum name="eventCfg" value="8" EnumValue="回城声音" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    <Track trackName="PlayActionSoundTick1" eventType="PlayActionSoundTick" guid="b743f483-6cfc-465b-a5ad-8f69ca24fca7" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Event eventName="PlayActionSoundTick" time="6.983" isDuration="false" guid="6da0b670-da28-41d6-ac8f-10f04027214b">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <Enum name="eventCfg" value="9" EnumValue="落地声音" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    <Track trackName="ChangeHDHeightDuration0" eventType="ChangeHDHeightDuration" guid="ecad8726-bd8a-4d08-bc0c-566ca0eac3cb" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Event eventName="ChangeHDHeightDuration" time="0.000" length="7.000" isDuration="true" guid="f0ea711b-8741-4ed0-abc9-3a8e5a007f43">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <int name="heightChange" value="850" refParamName="" useRefParam="false" />\n        <float name="changeTime" value="0.100" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="59901" />\n    </Track>\n    <Track trackName="SetObjectDirectionTick0" eventType="SetObjectDirectionTick" guid="e2d5eb1c-7475-4294-9902-43578479a9e5" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Event eventName="SetObjectDirectionTick" time="0.000" isDuration="false" guid="0e43b879-fe54-4988-9499-a7496004f721">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <int name="rotationY" value="180" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="59902" />\n    </Track>\n    <Track trackName="鱼" eventType="FilterTargetType" guid="73e2d26a-df00-4f12-b05b-5e1614eb4fcb" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Event eventName="FilterTargetType" time="0.000" isDuration="false" guid="8fd10b8e-c041-4038-bade-d633f7a52d7e">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <bool name="bFilterBufferLayers" value="true" refParamName="" useRefParam="false" />\n        <int name="buffId" value="599160" refParamName="" useRefParam="false" />\n        <Enum name="operatorType" value="4" EnumValue="大于" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="59901" />\n    </Track>\n    <Track trackName="SetAnimationParamsDuration0" eventType="SetAnimationParamsDuration" guid="4ac3908d-c3a8-4d88-b0de-63bd76e47d73" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Condition id="31" guid="73e2d26a-df00-4f12-b05b-5e1614eb4fcb" status="true" />\n      <Event eventName="SetAnimationParamsDuration" time="0.000" length="8.500" isDuration="true" guid="359c36af-dd58-4e1e-a6ac-c641040a585e">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <Array name="boolNames" refParamName="" useRefParam="false" type="String">\n          <String value="Spell1_11" />\n        </Array>\n        <Array name="boolValues" refParamName="" useRefParam="false" type="bool">\n          <bool value="false" />\n        </Array>\n        <bool name="bForceSetParamWhenLeave" value="true" refParamName="" useRefParam="false" />\n        <Array name="leaveBoolNames" refParamName="" useRefParam="false" type="String">\n          <String value="Spell1_11" />\n        </Array>\n        <Array name="leaveBoolValues" refParamName="" useRefParam="false" type="bool">\n          <bool value="false" />\n        </Array>\n      </Event>\n      <SkinOrAvatarList id="59901" />\n    </Track>\n    <Track trackName="SetAnimationParamsDuration0" eventType="SetAnimationParamsDuration" guid="3be2cbd6-b9a4-4ee6-9f63-7de827163d4f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Condition id="31" guid="73e2d26a-df00-4f12-b05b-5e1614eb4fcb" status="true" />\n      <Event eventName="SetAnimationParamsDuration" time="0.000" length="8.500" isDuration="true" guid="dd227522-03fd-48c0-b2c4-9e821d933981">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <Array name="boolNames" refParamName="" useRefParam="false" type="String">\n          <String value="Action" />\n        </Array>\n        <Array name="boolValues" refParamName="" useRefParam="false" type="bool">\n          <bool value="false" />\n        </Array>\n        <bool name="bForceSetParamWhenLeave" value="true" refParamName="" useRefParam="false" />\n        <Array name="leaveBoolNames" refParamName="" useRefParam="false" type="String">\n          <String value="Action" />\n        </Array>\n        <Array name="leaveBoolValues" refParamName="" useRefParam="false" type="bool">\n          <bool value="false" />\n        </Array>\n      </Event>\n      <SkinOrAvatarList id="59901" />\n    </Track>\n    <Track trackName="SetAnimationParamsDuration0" eventType="SetAnimationParamsDuration" guid="6a5f9d29-40b3-48bc-a366-bad0dbdd5a55" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Condition id="31" guid="73e2d26a-df00-4f12-b05b-5e1614eb4fcb" status="true" />\n      <Event eventName="SetAnimationParamsDuration" time="0.000" length="8.500" isDuration="true" guid="ceca7a32-b405-4dbd-aa44-09d7f1b4e25f">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <Array name="boolNames" refParamName="" useRefParam="false" type="String">\n          <String value="Action3" />\n        </Array>\n        <Array name="boolValues" refParamName="" useRefParam="false" type="bool">\n          <bool value="false" />\n        </Array>\n        <bool name="bForceSetParamWhenLeave" value="true" refParamName="" useRefParam="false" />\n        <Array name="leaveBoolNames" refParamName="" useRefParam="false" type="String">\n          <String value="Action3" />\n        </Array>\n        <Array name="leaveBoolValues" refParamName="" useRefParam="false" type="bool">\n          <bool value="false" />\n        </Array>\n      </Event>\n      <SkinOrAvatarList id="59901" />\n    </Track>\n'}}, ('59903',): {'replace': [('Project\\\\Assets\\\\Prefabsets/Prefabs/Prefab_Skill_Effects/Hero_Skill_Effects/599_LvMeng/', 'prefab_skill_effects/hero_skill_effects/599_LvMeng/'), ('Project/Assets/Prefabs/Prefab_Skill_Effects/Hero_Skill_Effects/599_LvMeng/', 'prefab_skill_effects/hero_skill_effects/599_LvMeng/')], 'track': {'59903_back.xml': '     <Track trackName="SetAnimationParamsTick0" eventType="SetAnimationParamsTick" guid="1a43db55-7e55-4650-8fc8-485dc9388dd7" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Event eventName="SetAnimationParamsTick" time="0.000" isDuration="false" guid="e188302f-c817-43c3-9b03-29a80449c1a5">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <Array name="boolNames" refParamName="" useRefParam="false" type="String">\n          <String value="Spell1_1_Start" />\n        </Array>\n        <Array name="boolValues" refParamName="" useRefParam="false" type="bool">\n          <bool value="true" />\n        </Array>\n      </Event>\n      <SkinOrAvatarList id="59900" />\n    </Track>\n    <Track trackName="SetAnimationParamsTick0" eventType="SetAnimationParamsTick" guid="52558401-faf3-433d-a266-0afec9828079" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Event eventName="SetAnimationParamsTick" time="0.066" isDuration="false" guid="bf05ba31-9598-4dfe-a51c-8b3300833e23">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <Array name="boolNames" refParamName="" useRefParam="false" type="String">\n          <String value="Spell1_1_Start" />\n        </Array>\n        <Array name="boolValues" refParamName="" useRefParam="false" type="bool">\n          <bool value="false" />\n        </Array>\n      </Event>\n      <SkinOrAvatarList id="59900" />\n    </Track>\n    <Track trackName="PlayAnimDuration0" eventType="PlayAnimDuration" guid="b0385f7f-12cb-448c-8229-9d3c0d84d745" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" OrConditions="true" SkinAvatarFilterType="9">\n      <Event eventName="PlayAnimDuration" time="0.000" length="0.600" isDuration="true" guid="47328856-0b2e-408a-a53c-291e17f46e48">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="clipName" value="Spell1_11" refParamName="" useRefParam="false" />\n        <int name="layer" value="3" refParamName="" useRefParam="false" />\n        <float name="endTime" value="999999.000" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="59900" />\n    </Track>\n', 'S1.xml': '     <Track trackName="SpawnBulletTick0" eventType="SpawnBulletTick" guid="82100141-8ca0-46c5-b959-23564e8f5a65" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="false" SkinAvatarFilterType="11">\n<Event eventName="SpawnBulletTick" time="0.000" isDuration="false" guid="a9e02aa3-648e-4c24-8147-a6076fac66fe">\n<TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n<String name="ActionName" value="Prefab_Characters/Prefab_Hero/599_LvMeng/skill/59903_back" refParamName="" useRefParam="false" />\n<int name="bulletTypeId" value="5991" refParamName="" useRefParam="false" />\n</Event>\n<SkinOrAvatarList id="59903" />\n</Track>\n'}, 'delete_track': {'59903_back.xml': '    <Track trackName="SetObjectDirectionTick0" eventType="SetObjectDirectionTick" guid="bfd40387-137b-4fbb-b7ca-ca155e9c2612" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Event eventName="SetObjectDirectionTick" time="0.000" isDuration="false" guid="9a161255-4e35-42d6-a4ff-c57342302a18">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <int name="rotationY" value="180" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n'}}, ('00000',): {'replace': [('abc', 'xyz')], 'track': {'S1B1.xml': '\n<Track trackName="NewSkin">\n</Track>\n'}, 'folders': {'Ages/CommonActions/commonresource': [('old2', 'new2')]}}, 'track': {'Ages/CommonActions/commonresource': {'DaofengSprint.xml': '    <Track trackName="PlayAnimDuration0" eventType="PlayAnimDuration" guid="bc64a85a-d27c-498d-953d-1b3a3d8b573d" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Event eventName="PlayAnimDuration" time="0.000" length="1.000" isDuration="true" guid="bbcd208a-f482-45fb-99cd-7cdf7c7f26aa">\n        <TemplateObject name="targetId" objectName="target" id="1" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="clipName" value="11620/Awaken/Dance16_Sprint_end" refParamName="" useRefParam="false"/>\n        <float name="crossFadeTime" value="0.133" refParamName="" useRefParam="false"/>\n        <float name="endTime" value="999999.000" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="11600"/>\n    </Track>\n'}}, 'delete_track': {'5.xml': '    <Track trackName="SetObjectDirectionTick0" eventType="SetObjectDirectionTick" guid="bfd40387-137b-4fbb-b7ca-ca155e9c2612" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n      <Event eventName="SetObjectDirectionTick" time="0.000" isDuration="false" guid="9a161255-4e35-42d6-a4ff-c57342302a18">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <int name="rotationY" value="180" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n'}}
_11620_target = {'1': '1162001', '2': '1162002'}.get(_SKIN_CHOICES.get('11620', ''), '11620_5')
config['11620',]['replace'] = [('_Skin20', '_Skin20_AW5'), ('11620_3', _11620_target)]

def replace_file(file_path, patterns):
    try:
        with open(file_path, 'rb') as f:
            if f.read(3) == b'"Jg': return
        with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
        old = content
        for find, replace in patterns: content = re.sub(find, replace, content, flags=re.I)
        if old != content:
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
            print
    except: pass

def insert_track(file_path, new_track):
    try:
        with open(file_path, 'r', encoding='utf-8') as f: content = f.read()
        track = new_track if new_track.endswith('\n') else new_track + '\n'
        new_content, count = re.subn('(</Track>[ \\t]*\\r?\\n)([ \\t]*</Action>)', lambda m: m.group(1) + track + m.group(2), content, count=1)
        if not count: new_content, count = re.subn('(</Track>\\s*)(\\s*</Action>)', lambda m: m.group(1) + track + m.group(2), content, count=1)
        if count:
            with open(file_path, 'w', encoding='utf-8') as f: f.write(new_content)
            print
    except: pass

def remove_track(file_path, track_text):
    try:
        with open(file_path, 'r', encoding='utf-8') as f: content = f.read()
        if track_text not in content:
            print
            return
        new_content = content.replace(track_text, '', 1)
        with open(file_path, 'w', encoding='utf-8') as f: f.write(new_content)
        print
    except: pass
images = os.listdir(image_folder)
for key, data in config.items():
    skin_id = key[0]
    if not any((os.path.splitext(x)[0] == skin_id for x in images)):
        print
        continue
    hero_prefix = skin_id[:3]
    hero = None
    for folder in heroes:
        if folder.startswith(hero_prefix + '_'):
            hero = folder
            break
    if hero is None:
        print
        continue
    skill_path = os.path.join(hero, 'skill')
    print
    if 'replace' in data:
        for root, dirs, files in os.walk(skill_path):
            for file in files:
                if file.endswith('.xml') or file.endswith('.bytes'): replace_file(os.path.join(root, file), data['replace'])
    if 'track' in data:
        for key, value in data['track'].items():
            if isinstance(value, str):
                file_path = os.path.join(skill_path, key)
                if os.path.exists(file_path): insert_track(file_path, value)
                else: print
            elif isinstance(value, dict):
                for filename, track in value.items():
                    file_path = os.path.join(key, filename)
                    if os.path.exists(file_path): insert_track(file_path, track)
                    else: print
    if 'delete_track' in data:
        for key, value in data['delete_track'].items():
            if isinstance(value, str):
                file_path = os.path.join(skill_path, key)
                if os.path.exists(file_path): remove_track(file_path, value)
                else: print
            elif isinstance(value, dict):
                for filename, track in value.items():
                    file_path = os.path.join(key, filename)
                    if os.path.exists(file_path): remove_track(file_path, track)
                    else: print
    if 'folders' in data:
        for folder, patterns in data['folders'].items():
            if not os.path.exists(folder): continue
            for root, dirs, files in os.walk(folder):
                for file in files: replace_file(os.path.join(root, file), patterns)
print
guid_patterns = []
global_patterns = []
dir_path = '133_DiRenJie/skill'
image_folder = 'Tasks'
required_image = '13311'
global_patterns = [('_Skin11" refParamName=', f'_Skin11_AW2" refParamName='), ('Play_DiRenJie_Voice_Dead_Skin11_AW2" refParamName=', f'Play_DiRenJie_Voice_Dead_Skin11_AW3" refParamName='), ('_Voice_Anger_Skin11_AW2" refParamName=', f'_Voice_Anger_Skin11_AW3" refParamName='), ('_Voice_Short_Skin11_AW2" refParamName=', f'_Voice_Short_Skin11_AW3" refParamName='), ('Play_DiRenJie_Voice_Skill_B_Skin11_AW2" refParamName=', f'Play_DiRenJie_Voice_Skill_B_Skin11_AW3" refParamName='), ('Play_DiRenJie_Voice_Skill_C_Skin11_AW2" refParamName=', f'Play_DiRenJie_Voice_Skill_C_Skin11_AW3" refParamName=')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '133_DiRenJie/skill'
image_folder = 'Tasks'
skin_id = '13314'
image_found = any((f.startswith(skin_id) and f.lower().endswith(('.jpg', '.png', '.jpeg')) for f in os.listdir(image_folder)))
if not image_found: print
else:
    global_patterns = [('/13314/13314/', f'/13314/'), ('"skinId" value="13315"', f'"skinId" value="13300"'), ('<SkinOrAvatarList id="13300" />', f'<SkinOrAvatarList id="13300" />\n      <SkinOrAvatarList id="13314" />'), ('prefab_characters/prefab_hero/133_DiRenJie/DiRenJie_spell03_cutin01', f'prefab_skill_effects/hero_skill_effects/133_DiRenJie/13314/DiRenJie_spell03_cutin01')]
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '136_wuzetian/skill'
image_folder = 'Tasks'
required_image = '13602'
global_patterns = [('_Skin2', '')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '136_wuzetian/skill'
image_folder = 'Tasks'
required_image = '13609'
guids = ['4919ffb7-209b-4b3f-95bb-6c2f5f776f57', '073ea237-d799-4e19-ba15-fb858a61e5bc']
guid_patterns = [('<SkinOrAvatarList id="13600" />', '<SkinOrAvatarList id="13609" />'), ('"skinId" value="13600"', '"skinId" value="13609"')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '137_SiMaYi/skill'
image_folder = 'Tasks'
required_image = '13706'
guids = ['7e6b69c3-4a8c-40e5-bbc7-971898233929', '3c768b7e-4dda-4bc8-9684-82f92dfe89b8', '7e6b69c3-4a8c-40e5-bbc7-971898233929', 'aaa5bab4-80b1-49b1-a784-a1a786721b64', '13f98c0c-0c95-4e18-aeb2-1fef43e76e8b', '8dec981d-765a-43f3-a114-2fe8e67ce247', '13f98c0c-0c95-4e18-aeb2-1fef43e76e8b', '13145846-6c9b-49e3-afa4-208d0c09783c', '13f98c0c-0c95-4e18-aeb2-1fef43e76e8b', 'c7791c18-7291-49df-977d-9fc5a5d93245']
guid_patterns = [('<SkinOrAvatarList id="13700" />', '<SkinOrAvatarList id="13706" />'), ('"skinId" value="13700"', '"skinId" value="13706"')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '140_guanyu/skill'
image_folder = 'Tasks'
required_image = '14002'
global_patterns = [('prefab_skill_effects/hero_skill_effects/140_guanyu/14002/guanyu_attack01_spell01', 'prefab_skill_effects/hero_skill_effects/140_guanyu/guanyu_attack01_spell01'), ('prefab_skill_effects/hero_skill_effects/140_guanyu/14002/guanyu_attack01_spell04', 'prefab_skill_effects/hero_skill_effects/140_guanyu/guanyu_attack01_spell04')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '141_Diaochan/skill'
image_folder = 'Tasks'
skin_id = '14111'
image_found = any((f.startswith(skin_id) and f.lower().endswith(('.jpg', '.png', '.jpeg')) for f in os.listdir(image_folder)))
if not image_found: print
else:
    guids = ['8f286ccb-5124-446a-a1b1-b72f7a82dd09', '4cd2db1b-e00b-4b71-916f-e9c0b1b21d07']
    guid_patterns = [(f'<SkinOrAvatarList id="14118" />', f'<SkinOrAvatarList id="{skin_id}" />'), (f'"skinId" value="14118"', f'"skinId" value="14100"')]
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, flags=re.DOTALL)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '149_liubang/skill'
image_folder = 'Tasks'
required_image = '14905'
global_patterns = [('prefab_skill_effects/hero_skill_effects/149_liubang/14905/149_spell_02_blue', 'prefab_skill_effects/hero_skill_effects/149_liubang/149_spell_02_blue'), ('prefab_skill_effects/hero_skill_effects/149_liubang/14905/149_spell_02_red', 'prefab_skill_effects/hero_skill_effects/149_liubang/149_spell_02_red')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '150_HanXin/skill'
image_folder = 'Tasks'
required_image = '15004'
global_patterns = [('prefab_skill_effects/hero_skill_effects/150_hanxin/15004/', 'prefab_skill_effects/COMPONENT_EFFECTS/15033/15037/')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '150_HanXin/skill'
image_folder = 'Tasks'
skin_id = '15012'
image_found = any((f.startswith(skin_id) and f.lower().endswith(('.jpg', '.png', '.jpeg')) for f in os.listdir(image_folder)))
if not image_found: print
else:
    global_patterns = [('prefab_skill_effects/hero_skill_effects/150_hanxin/', 'prefab_skill_effects/hero_skill_effects/150_hanxin/15012/')]
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '150_HanXin/skill'
image_folder = 'Tasks'
skin_id = '15015'
image_found = any((f.startswith(skin_id) and f.lower().endswith(('.jpg', '.png', '.jpeg')) for f in os.listdir(image_folder)))
if not image_found: print
else:
    global_patterns = [('guid="ca1ffb7f-b6a8-4320-b14a-f4f2b6e5084d">\\n        <TemplateObject name="targetId" objectName="None" id="-1" isTemp="false" refParamName="" useRefParam="false" />\\n        <TemplateObject name="objectSpaceId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/150_hanxin/15015/hanxin_attack03_spell01', 'guid="ca1ffb7f-b6a8-4320-b14a-f4f2b6e5084d">\\n        <TemplateObject name="targetId" objectName="None" id="-1" isTemp="false" refParamName="" useRefParam="false" />\\n        <TemplateObject name="objectSpaceId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/150_hanxin/15015/hanxin_attack03_spell01" refParamName="" useRefParam="false" />\\n        <String name="resourceName2" value="prefab_skill_effects/hero_skill_effects/150_hanxin/15015/Hanxin_attack03_spell01a'), ('guid="7fdcb80c-b70e-4561-994b-eaf31b8f27d0">\\n        <TemplateObject name="targetId" objectName="None" id="-1" isTemp="false" refParamName="" useRefParam="false" />\\n        <TemplateObject name="objectSpaceId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/150_hanxin/15015/hanxin_attack03_spell03', 'guid="7fdcb80c-b70e-4561-994b-eaf31b8f27d0">\\n        <TemplateObject name="targetId" objectName="None" id="-1" isTemp="false" refParamName="" useRefParam="false" />\\n        <TemplateObject name="objectSpaceId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/150_hanxin/15015/hanxin_attack03_spell03" refParamName="" useRefParam="false" />\\n        <String name="resourceName2" value="prefab_skill_effects/hero_skill_effects/150_hanxin/15015/hanxin_attack03_spell03a')]
    guids = ['65cc4384-243a-4ae9-b321-e3eeb5f5fdd9']
    guid_patterns = [(f'<SkinOrAvatarList id="15000" />', f'<SkinOrAvatarList id="{skin_id}" />'), (f'"skinId" value="15000"', f'"skinId" value="{skin_id}"')]
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, flags=re.DOTALL)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '150_HanXin/skill'
image_folder = 'Tasks'
required_image = '15015'
targets = {'S2.xml': '    <Track trackName="15015" eventType="TriggerParticleTick" guid="e7226a7f-ad02-480e-94ac-a421310a2024" enabled="false" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n <Event eventName="TriggerParticleTick" time="0.000" isDuration="false" guid="78ab279a-01bd-4ac6-88f4-f9c86745462b">\n <TemplateObject name="targetId" objectName="None" id="-1" isTemp="false" refParamName="" useRefParam="false" />\n <TemplateObject name="objectSpaceId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/150_HanXin/15015/hanxin_attack01_spell05.prefab" refParamName="" useRefParam="false" />\n <float name="lifeTime" value="1.200" refParamName="" useRefParam="false" />\n <EulerAngle name="bindRotOffset" x="0.000" y="180.000" z="0.000" refParamName="" useRefParam="false" />\n <Vector3i name="scalingInt" x="10000" y="10000" z="10000" refParamName="" useRefParam="false" />\n </Event>\n </Track>\n'}

def insert_text(file_path, new_text):
    with open(file_path, 'r', encoding='utf-8') as f: content = f.read()
    pattern = '(</Track>\\s*)(\\s*</Action>)'
    new_content, count = re.subn(pattern, '\\1' + new_text + '\\2', content, count=1)
    if count > 0:
        with open(file_path, 'w', encoding='utf-8') as f: f.write(new_content)
        print
    else: print
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for target_file, new_track in targets.items():
        file_path = os.path.join(dir_path, target_file)
        if os.path.exists(file_path): insert_text(file_path, new_track)
        else: print
dir_path = '154_HuaMuLan/skill'
image_folder = 'Tasks'
required_image = '15412'
global_patterns = [('prefab_skill_effects/hero_skill_effects/154_HuaMuLan/15412/15413_HuaMuLan_Red', 'Prefab_Skill_Effects/Hero_Skill_Effects/154_HuaMuLan/15413_HuaMuLan_Red'), ('prefab_skill_effects/hero_skill_effects/154_HuaMuLan/15412/15412/huamulan_Skill_pingmu', 'Prefab_Skill_Effects/Hero_Skill_Effects/154_HuaMuLan/15412/huamulan_Skill_pingmu'), ('prefab_skill_effects/hero_skill_effects/154_HuaMuLan/15412/15412/huamulan_Skill_pingmu_01', 'Prefab_Skill_Effects/Hero_Skill_Effects/154_HuaMuLan/15412/huamulan_Skill_pingmu_01')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '156_zhangliang/skill'
image_folder = 'Tasks'
required_image = '15611'
guids = ['c42c43de-4c89-4c00-9e34-6f10572e648d', '497fa741-ae8e-4688-a18f-afbdd67ae822', '0633280e-6e09-4e92-afc9-48d31a741cc8', 'bb1fa572-ee15-4620-816d-aac0b45e6b28', 'f45e8919-bebc-4616-b6a2-563c40570f2c', '386b9618-8fca-4a28-93f7-082f2115693a', 'e297b48e-2764-4c85-af78-3fcf1fd1676e', 'dc3030b3-9224-4e74-8493-4ba495f43d0a']
guid_patterns = [('<SkinOrAvatarList id="15600" />', '<SkinOrAvatarList id="15611" />'), ('"skinId" value="15600"', '"skinId" value="15611"')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '157_BuZhiHuoWu/skill'
image_folder = 'Tasks'
skin_id = '15704'
image_found = any((f.startswith(skin_id) and f.lower().endswith(('.jpg', '.png', '.jpeg')) for f in os.listdir(image_folder)))
if not image_found: print
else:
    global_patterns = [('<String name="clipName" value="', '<String name="clipName" value="15704/'), ('<String name="clipName" value="15704/Hit"', '<String name="clipName" value="Hit"'), ('<String name="clipName" value="15704/Dead"', '<String name="clipName" value="Dead"'), ('System.String">Atk', 'System.String">15704/Atk'), ('System.String">Stun', 'System.String">15704/Stun'), ('System.String">Spell2', 'System.String">15704/Spell2'), ('System.String">Spell1_2', 'System.String">15704/Spell1_2'), ('System.String">Spell1_1', 'System.String">15704/Spell1_1'), ('System.String">Spell1_1_2', 'System.String">15704/Spell1_1_2'), ('System.String">Spell3', 'System.String">15704/Spell3')]
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '157_BuZhiHuoWu/skill'
image_folder = 'Tasks'
required_image = '15710'
guids = ['cba92aa3-5ae1-42d5-aaea-901487aabf7a']
guid_patterns = [('<SkinOrAvatarList id="15700" />', '<SkinOrAvatarList id="15710" />'), ('"skinId" value="15700"', '"skinId" value="15710"')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '159_Dolia/skill'
image_folder = 'Tasks'
required_image = '15903'
guids = ['c9ca637a-ab4c-41b8-8abb-05405b59f6dd', 'd21b2c1d-f7f5-4cdd-a3c1-5469ca25624d', 'bead084f-d833-4191-8222-04d4fa8bae69', '05d7834e-970f-4728-bbf3-043d9bab51de', '279a37fb-911c-4622-80b2-d1af3d73e486', 'a0fe32a7-335e-46bf-9c89-e8eda6531e67', 'f28b769b-08cd-4bea-a148-11353104893a', 'c3be4fb1-0fe0-4289-997c-0097e8ae2132', 'eee0ccfa-5409-4fe4-974a-9bcb4659051a', '86fd6b6e-bb4f-45c0-9fb7-b4edc915195f', '57b695d6-362f-4e64-a938-608e72a59fdb', 'd393f36d-2f39-47b0-89be-a726b97560b9']
guid_patterns = [('<SkinOrAvatarList id="15900" />', '<SkinOrAvatarList id="15903" />'), ('"skinId" value="15900"', '"skinId" value="15903"')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '163_juyoujing/skill'
image_folder = 'Tasks'
required_image = '16307'
global_patterns = [('16307/16307/', '16307/')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '163_juyoujing/skill'
image_folder = 'Tasks'
required_image = '16310'
global_patterns = [('prefab_skill_effects/hero_skill_effects/163_juyoujing/', 'prefab_skill_effects/hero_skill_effects/163_juyoujing/16310/'), ('_Attack_1" refParamName=""', '_Attack_1_Skin10" refParamName=""'), ('_Attack_2" refParamName=""', '_Attack_2_Skin10" refParamName=""'), ('_Hit_1" refParamName=""', '_Hit_1_Skin10" refParamName=""'), ('_Hit_2" refParamName=""', '_Hit_2_Skin10" refParamName=""'), ('_Short" refParamName=""', '_Short_Skin10" refParamName=""'), ('_Passive_Attack" refParamName=""', '_Passive_Attack_Skin10" refParamName=""'), ('_Anger" refParamName=""', '_Anger_Skin10" refParamName=""'), ('_Hit" refParamName=""', '_Hit_Skin10" refParamName=""'), ('_VOX_Dead" refParamName=""', '_VOX_Dead_Skin10" refParamName=""'), ('_Passive_Ready" refParamName=""', '_Passive_Ready_Skin10" refParamName=""'), ('_Skill_A" refParamName=""', '_Skill_A_Skin10" refParamName=""'), ('_Skill_B" refParamName=""', '_Skill_B_Skin10" refParamName=""'), ('_Skill_C" refParamName=""', '_Skill_C_Skin10" refParamName=""')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '166_yasewang/skill'
image_folder = 'Tasks'
skin_id = '16607'
image_found = any((f.startswith(skin_id) and f.lower().endswith(('.jpg', '.png', '.jpeg')) for f in os.listdir(image_folder)))
if not image_found: print
else:
    global_patterns = [('prefab_skill_effects/common_effects/jiasu_tongyong_01', 'prefab_skill_effects/hero_skill_effects/166_yasewang/16607/jiasu_01'), ('prefab_skill_effects/tongyong_effects/huanling_effect/Chongci_buff_01', 'prefab_skill_effects/hero_skill_effects/166_yasewang/16607/Chongci_buff_01'), ('prefab_skill_effects/tongyong_effects/huanling_effect/T3_XiangYu_Chongci_buff_01', 'prefab_skill_effects/hero_skill_effects/166_yasewang/16607/T3_XiangYu_Chongci_buff_01')]
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '167_WuKong/skill'
image_folder = 'Tasks'
required_image = '16707'
global_patterns = [('Play_WuKong_Attack_Hit_1_Skin7', 'Play_WuKong_Attack_Hit_1_Skin7_AW3'), ('Play_WuKong_Attack_1_Skin7', 'Play_WuKong_Attack_1_Skin7_AW3'), ('Play_WuKong_Attack_2_Skin7', 'Play_WuKong_Attack_2_Skin7_AW3'), ('Play_WuKong_VO_Short_Skin7', 'Play_WuKong_VO_Short_Skin7_AW4'), ('Play_WuKong_VO_Anger_Skin7', 'Play_WuKong_VO_Anger_Skin7_AW4'), ('Play_WuKong_Skill_Passive_Hit1_Skin7', 'Play_WuKong_Skill_Passive_Hit1_Skin7_AW3'), ('Play_WuKong_Skill_Passive_Hit2_Skin7', 'Play_WuKong_Skill_Passive_Hit2_Skin7_AW3'), ('Play_WuKong_Skill_Passive_Hit3_Skin7', 'Play_WuKong_Skill_Passive_Hit3_Skin7_AW3'), ('Play_WuKong_Skill_B_2_Skin7', 'Play_WuKong_Skill_B_2_Skin7_AW3'), ('Play_WuKong_Skill_B_Hit_Skin7', 'Play_WuKong_Skill_B_Hit_Skin7_AW3'), ('Play_WuKong_VO_Dead_Skin7', 'Play_WuKong_VO_Dead_Skin7_AW4'), ('Play_WuKong_Skill_A_2_Skin7', 'Play_WuKong_Skill_A_2_Skin7_AW3'), ('Play_WuKong_Skill_A_Hit_Skin7', 'Play_WuKong_Skill_A_Hit_Skin7_AW3'), ('Play_WuKong_Skill_A_1_Skin7', 'Play_WuKong_Skill_A_1_Skin7_AW3'), ('Play_WuKong_VO_Skill_A_Skin7', 'Play_WuKong_VO_Skill_A_Skin7_AW4'), ('Play_WuKong_Skill_A_Run_Skin7', 'Play_WuKong_Skill_A_Run_Skin7_AW3'), ('Stop_WuKong_Skill_A_Run_Skin7', 'Stop_WuKong_Skill_A_Run_Skin7_AW3'), ('Play_WuKong_Skill_B_1_Skin7', 'Play_WuKong_Skill_B_1_Skin7_AW3'), ('Play_WuKong_VO_Skill_B_Skin7', 'Play_WuKong_VO_Skill_B_Skin7_AW4'), ('Play_WuKong_Skill_C_Skin7', 'Play_WuKong_Skill_C_Skin7_AW3'), ('Play_WuKong_VO_Skill_C_Skin7', 'Play_WuKong_VO_Skill_C_Skin7_AW4'), ('Play_WuKong_Skill_C_Skin7_AW3_01', 'Play_WuKong_Skill_C_01_Skin7_AW3'), ('Play_WuKong_Skill_C_Skin7_AW3_02', 'Play_WuKong_Skill_C_02_Skin7_AW3'), ('Play_WuKong_Skill_C_Skin7_AW3" refParamName=""', 'Play_WuKong_Skill_C_01_Skin7_AW3" refParamName=""'), ('Play_WuKong_Skill_C_Skin7_AW3_Hit" refParamName=""', 'Play_WuKong_Skill_C_Hit_Skin7_AW3" refParamName=""')]
guids = ['cf2fea9c-9cd1-4706-8245-426450b1978b', 'd8f53127-3348-410b-af89-76054c4a84af', 'd8f53127-3348-410b-af89-76054c4a84af', '817e473d-e7ad-4d3c-98e3-208f37995506']
guid_patterns = [('<SkinOrAvatarList id="16700" />', '<SkinOrAvatarList id="16707" />'), ('"skinId" value="16700"', '"skinId" value="16707"')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '174_YuJi/skill'
image_folder = 'Tasks'
required_image = '17408'
global_patterns = [('/17408/17408/', '/17408/'), ('Project/Assets/Prefabs/prefab_skill_effects/hero_skill_effects/', 'prefab_skill_effects/hero_skill_effects/'), ('Project\\\\Assets\\\\Prefabs\\\\Prefab_Skill_Effects\\\\Hero_Skill_Effects\\\\174_YuJi\\\\17408\\\\', 'prefab_skill_effects/hero_skill_effects/174_YuJi/17408/')]
guids = ['e26fb4da-d30a-4a1c-b584-2e3377ff2860', '91728731-2681-40a9-80dc-71d2d8aa7080', 'b7a9788e-9089-4d5a-a088-0fd3ea8c1da8', 'a51f151a-5580-4e94-b08b-81f5b146b878']
guid_patterns = [('<SkinOrAvatarList id="17400" />', '<SkinOrAvatarList id="17408" />'), ('"skinId" value="17400"', '"skinId" value="17408"')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '189_GuiGuZi/skill'
image_folder = 'Tasks'
required_image = '18906'
global_patterns = [('Play_189_Krizzix_Attack', 'Play_189_Krizzix_Attack_Skin6'), ('Play_189_Krizzix_Attack_Hit', 'Play_189_Krizzix_Attack_Hit_Skin6'), ('Play_189_Krizzix_Passive', 'Play_189_Krizzix_Passive_Skin6'), ('Play_189_Krizzix_Passive_GetBuff', 'Play_189_Krizzix_Passive_GetBuff_Skin6'), ('Play_189_Krizzix_Passive_Hit', 'Play_189_Krizzix_Passive_Hit_Skin6'), ('Play_189_Krizzix_Skill_A', 'Play_189_Krizzix_Skill_A_Skin6'), ('Play_189_Krizzix_Skill_A_Hit', 'Play_189_Krizzix_Skill_A_Hit_Skin6'), ('Play_189_Krizzix_Skill_B', 'Play_189_Krizzix_Skill_B_Skin6'), ('Play_189_Krizzix_Skill_B_Dizzy', 'Play_189_Krizzix_Skill_B_Dizzy_Skin6'), ('Play_189_Krizzix_Skill_B_Hit', 'Play_189_Krizzix_Skill_B_Hit_Skin6'), ('Play_189_Krizzix_Skill_B_Shield', 'Play_189_Krizzix_Skill_B_Shield_Skin6'), ('Play_189_Krizzix_Skill_B_Shield_End', 'Play_189_Krizzix_Skill_B_Shield_End_Skin6'), ('Play_189_Krizzix_Skill_C_Appear', 'Play_189_Krizzix_Skill_C_Appear_Skin6'), ('Play_189_Krizzix_Skill_C_Stealth', 'Play_189_Krizzix_Skill_C_Stealth_Skin6'), ('Play_GuiGuZi_Skill_C_End', 'Play_GuiGuZi_Skill_C_End_Skin6'), ('Play_Krizzix_VOX_Anger', 'Play_Krizzix_VOX_Anger_Skin6'), ('Play_Krizzix_VOX_Dead', 'Play_Krizzix_VOX_Dead_Skin6'), ('Play_Krizzix_VOX_Short', 'Play_Krizzix_VOX_Short_Skin6'), ('Play_Krizzix_VOX_Skill_A', 'Play_Krizzix_VOX_Skill_A_Skin6'), ('Play_Krizzix_VOX_Skill_B', 'Play_Krizzix_VOX_Skill_B_Skin6'), ('Play_Krizzix_VOX_Skill_C', 'Play_Krizzix_VOX_Skill_C_Skin6')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '190_ZhuGeLiang/skill'
image_folder = 'Tasks'
required_image = '19009'
global_patterns = [('19009/19009/', '19009/')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '190_ZhuGeLiang/skill'
image_folder = 'Tasks'
required_image = '19015'
global_patterns = [('/19015/19015/', '/19015/')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '190_ZhuGeLiang/skill'
image_folder = 'Tasks'
skin_id = '19016'
image_found = any((f.startswith(skin_id) and f.lower().endswith(('.jpg', '.png', '.jpeg')) for f in os.listdir(image_folder)))
if not image_found: print
else:
    print
    INSERT_TASKS = [{'target_guid': '6b9feb3d-0e28-4e32-9489-4a0bfd8b8cad', 'new_xml': '<root>\n    <Track trackName="1" eventType="RemoveBuffTick" guid="678d6452-f57b-4b50-98a8-2beeba60b4e3" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n      <Event eventName="RemoveBuffTick" time="0.000" isDuration="false" guid="766aad1e-cad2-433a-8188-9afadc873d45">\n        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />\n        <int name="buffId" value="130912" refParamName="" useRefParam="false" />\n        <int name="BuffLayer" value="1" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    <Track trackName="2" eventType="RemoveBuffTick" guid="4bc39365-12db-48b2-9432-adb2685ee797" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n      <Event eventName="RemoveBuffTick" time="0.000" isDuration="false" guid="cae322dd-f223-4092-ae50-3138a2ffde5e">\n        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />\n        <int name="buffId" value="130913" refParamName="" useRefParam="false" />\n        <int name="BuffLayer" value="1" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    <Track trackName="3" eventType="RemoveBuffTick" guid="8e7d6254-8cce-4fb4-840d-29afb4dd63d1" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n      <Event eventName="RemoveBuffTick" time="0.000" isDuration="false" guid="a653bb56-8d70-40ad-9dda-23f73556b502">\n        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />\n        <int name="buffId" value="130914" refParamName="" useRefParam="false" />\n        <int name="BuffLayer" value="1" refParamName="" useRefParam="false" />\n      </Event>\n    </Track>\n    </root>'}, {'target_guid': 'b4dc6410-e552-4cbd-9058-6a340c69d51b', 'new_xml': '<root>\n    <Track trackName="7" eventType="HitTriggerTick" guid="e6bbf5a4-da8d-4399-82b9-08c39d3e2290" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="11">\n      <Event eventName="HitTriggerTick" time="0.000" isDuration="false" guid="3eab2773-f284-4065-904c-f38a08938afa">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <int name="SelfSkillCombineID_2" value="130912" refParamName="" useRefParam="false" />\n        <TemplateObject name="triggerId" objectName="None" id="-1" isTemp="false" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="19016" />\n    </Track>\n    <Track trackName="8" eventType="CheckRandomBuffTick" guid="5be6c2e1-2c46-44c8-a381-ad092089be58" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="11">\n      <Event eventName="CheckRandomBuffTick" time="0.000" isDuration="false" guid="8b07e66f-faee-40d0-bb74-7665273e9657">\n        <TemplateObject name="srcId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <Array name="skillBuffIDArray" refParamName="" useRefParam="false" type="int">\n          <int value="130912" />\n          <int value="130912" />\n        </Array>\n        <Array name="skillBuffIDEffectArray" refParamName="" useRefParam="false" type="int">\n          <int value="130913" />\n          <int value="130914" />\n        </Array>\n      </Event>\n      <SkinOrAvatarList id="19016" />\n    </Track>\n    <Track trackName="9" eventType="CheckSkillCombineConditionTick" guid="c581e5fe-988f-459e-8360-6b09543d517d" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="11">\n      <Event eventName="CheckSkillCombineConditionTick" time="0.000" isDuration="false" guid="fc9708d8-f226-4f24-8325-c1b750a2c5e7">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <int name="skillCombineId" value="130913" refParamName="" useRefParam="false" />\n        <Enum name="checkOPType" value="3" EnumValue="等于" refParamName="" useRefParam="false" />\n        <int name="skillCombineLevel" value="1" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="19016" />\n    </Track>\n    </root>'}]
    CONDITION_TASKS = [{'target_guid': 'b4dc6410-e552-4cbd-9058-6a340c69d51b', 'after_condition_guid': '0f419793-de79-4f4e-ab29-93d9226ff671', 'condition_xml': '<Condition id="9" guid="c581e5fe-988f-459e-8360-6b09543d517d" status="true" />'}]
    for filename in os.listdir(dir_path):
        if not filename.endswith('.xml'): continue
        filepath = os.path.join(dir_path, filename)
        with open(filepath, 'rb') as f: raw = f.read()
        if raw[:3] == b'"Jg':
            print
            continue
        for enc in ('utf-8', 'utf-8-sig', 'ISO-8859-1', 'cp1252'):
            try:
                content = raw.decode(enc)
                break
            except UnicodeDecodeError: continue
        else:
            print
            continue
        tree = ET.ElementTree(ET.fromstring(content))
        root = tree.getroot()
        modified = False
        for task in INSERT_TASKS:
            target = root.find(f'.//Track[@guid="{task['target_guid']}"]')
            if target is None: continue
            parent = None
            index = 0
            for p in root.iter():
                for i, child in enumerate(p):
                    if child is target:
                        parent = p
                        index = i
                        break
                if parent is not None: break
            if parent is None: continue
            new_root = ET.fromstring(task['new_xml'])
            for i, track in enumerate(list(new_root)): parent.insert(index + i, track)
            modified = True
            print
        for task in CONDITION_TASKS:
            target_track = root.find(f'.//Track[@guid="{task['target_guid']}"]')
            if target_track is None: continue
            after_cond = target_track.find(f'Condition[@guid="{task['after_condition_guid']}"]')
            if after_cond is None:
                print
                continue
            index = list(target_track).index(after_cond)
            new_condition = ET.fromstring(task['condition_xml'])
            target_track.insert(index + 1, new_condition)
            modified = True
            print
        if modified:
            ET.indent(tree, space='  ')
            tree.write(filepath, encoding='utf-8', xml_declaration=True)
            print
dir_path = '501_TelAnnas/skill'
image_folder = 'Tasks'
required_image = '50108'
global_patterns = [('50108/50108/', '50108/')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '501_TelAnnas/skill'
image_folder = 'Tasks'
required_image = '50112'
global_patterns = [('50112/50112/', '50112/')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '501_TelAnnas/skill'
image_folder = 'Tasks'
required_image = '50119'
guids = ['4aefda46-d5fd-4c4b-bab8-0b130579f2e0', '887a0db8-4977-46e6-9144-41faff6f30ab', '47168469-dd40-4e75-9419-f1b05a480256', 'ca6bfd94-03e9-45fb-8b3b-6a2df022e01a', '1a8e4d1e-ef95-4de4-ae08-5ef0ef63e019', '4aefda46-d5fd-4c4b-bab8-0b130579f2e0', 'f5dbe7f7-0a19-4e20-a64a-a10373920514', 'b0324d75-bace-431f-a10f-6bb5dd72ea6f', 'c61736a6-2ec7-478c-aceb-ba3bc3bd575a', '64f872de-2337-4b13-a529-57bd6785d29a', '4c3b0a17-4f1a-4db6-a804-1d718debfce1', '1a8e4d1e-ef95-4de4-ae08-5ef0ef63e019', '4aefda46-d5fd-4c4b-bab8-0b130579f2e0', 'ff0b995c-b977-48a9-9dbe-bdd93e1e49cb', '9759aa8b-8847-40a1-999a-b64e47ae8883', '75b1e593-3371-4ef3-b65a-5e85147ab51f', 'e0d8044e-5dfa-41a1-924d-22ce887ad389', '478fb198-b84e-4d15-bbf1-5ff83bf5b9c9', 'd37d7ef5-be51-435c-a42f-275ecb93c7aa']
guid_patterns = [('<SkinOrAvatarList id="50100" />', '<SkinOrAvatarList id="50119" />'), ('"skinId" value="50100"', '"skinId" value="50119"')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '501_TelAnnas/skill'
image_folder = 'Tasks'
required_image = '50108'
targets = {'S2B1.xml': '    <Track trackName="TriggerParticle0" eventType="TriggerParticle" guid="11351b3d-d443-4f94-95eb-0b45426dfef9" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n <Event eventName="TriggerParticle" time="0.000" length="1.500" isDuration="true" guid="90356797-6a65-4ce2-af36-c3bf619e7f1d">\n <TemplateObject name="targetId" id="3" objectName="bullet1" isTemp="true" refParamName="" useRefParam="false" />\n <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/501_TelAnnas/50108/TelAnnas_spell2_2.prefab" refParamName="" useRefParam="false" />\n <Vector3i name="scalingInt" x="10000" y="10000" z="10000" refParamName="" useRefParam="false" />\n <String name="syncAnimationName" value="" refParamName="" useRefParam="false" />\n <String name="customTagName" value="" refParamName="" useRefParam="false" />\n </Event>\n </Track>\n  <Track trackName="TriggerParticle0" eventType="TriggerParticle" guid="1c24fe6e-b652-4103-8fe7-887713563a47" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n <Event eventName="TriggerParticle" time="0.000" length="1.500" isDuration="true" guid="dc61a6e1-4ce8-4ddd-ad28-0e480bf1fe1d">\n <TemplateObject name="targetId" id="3" objectName="bullet1" isTemp="true" refParamName="" useRefParam="false" />\n <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/501_TelAnnas/50108/TelAnnas_spell2.prefab" refParamName="" useRefParam="false" />\n <Vector3i name="scalingInt" x="10000" y="10000" z="10000" refParamName="" useRefParam="false" />\n <String name="syncAnimationName" value="" refParamName="" useRefParam="false" />\n <String name="customTagName" value="" refParamName="" useRefParam="false" />\n </Event>\n </Track>\n'}

def insert_text(file_path, new_text):
    with open(file_path, 'r', encoding='utf-8') as f: content = f.read()
    pattern = '(</Track>\\s*)(\\s*</Action>)'
    new_content, count = re.subn(pattern, '\\1' + new_text + '\\2', content, count=1)
    if count > 0:
        with open(file_path, 'w', encoding='utf-8') as f: f.write(new_content)
        print
    else: print
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for target_file, new_track in targets.items():
        file_path = os.path.join(dir_path, target_file)
        if os.path.exists(file_path): insert_text(file_path, new_track)
        else: print
dir_path = '501_TelAnnas/skill'
image_folder = 'Tasks'
required_image = '50112'
targets = {'S2B1.xml': '     <Track trackName="TriggerParticle0" eventType="TriggerParticle" guid="40df8b56-1313-4476-a779-43b0c54ee2d0" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false">\n <Event eventName="TriggerParticle" time="0.000" length="1.000" isDuration="true" guid="a961fcf5-4f12-4ecf-8064-0f521597e1da">\n <TemplateObject name="targetId" id="3" objectName="bullet1" isTemp="true" refParamName="" useRefParam="false" />\n <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/501_TelAnnas/50112/TelAnnas_spell2.prefab" refParamName="" useRefParam="false" />\n <Vector3 name="bindPosOffset" x="0.000" y="0.000" z="2.000" refParamName="" useRefParam="false" />\n <Vector3i name="scalingInt" x="10000" y="10000" z="10000" refParamName="" useRefParam="false" />\n <String name="syncAnimationName" value="" refParamName="" useRefParam="false" />\n <String name="customTagName" value="" refParamName="" useRefParam="false" />\n </Event>\n </Track>\n <Track trackName="TriggerParticle0" eventType="TriggerParticle" guid="1cb82a05-c4ee-402d-8373-db31d613c8b0" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n <Event eventName="TriggerParticle" time="0.000" length="1.000" isDuration="true" guid="96bc0261-4155-49b0-bbe3-95a1d22c716a">\n <TemplateObject name="targetId" id="3" objectName="bullet1" isTemp="true" refParamName="" useRefParam="false" />\n <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/501_TelAnnas/50112/T2_TelAnnas_spell2.prefab" refParamName="" useRefParam="false" />\n <Vector3 name="bindPosOffset" x="0.000" y="0.000" z="2.000" refParamName="" useRefParam="false" />\n <Vector3i name="scalingInt" x="10000" y="10000" z="10000" refParamName="" useRefParam="false" />\n <String name="syncAnimationName" value="" refParamName="" useRefParam="false" />\n <String name="customTagName" value="" refParamName="" useRefParam="false" />\n </Event>\n </Track>\n'}

def insert_text(file_path, new_text):
    with open(file_path, 'r', encoding='utf-8') as f: content = f.read()
    pattern = '(</Track>\\s*)(\\s*</Action>)'
    new_content, count = re.subn(pattern, '\\1' + new_text + '\\2', content, count=1)
    if count > 0:
        with open(file_path, 'w', encoding='utf-8') as f: f.write(new_content)
        print
    else: print
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for target_file, new_track in targets.items():
        file_path = os.path.join(dir_path, target_file)
        if os.path.exists(file_path): insert_text(file_path, new_track)
        else: print
dir_path = '520_Veres/skill'
image_folder = 'Tasks'
required_image = '52011'
global_patterns = [('/52011/52011/', '/52011/')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '521_Florentino/skill'
image_folder = 'Tasks'
required_image = '52113'
global_patterns = [('/52113/52113/', f'/52113/')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '522_Errol/skill'
image_folder = 'Tasks'
required_image = '52204'
global_patterns = [('52204/52204/', '52204/')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '531_Keera/skill'
image_folder = 'Tasks'
required_image = '53107'
global_patterns = [('53107/53107/', '53107/')]
guids = ['fbc857c7-148f-4e3f-971b-866741b76c0f', 'f6ade9c1-8bab-4bd8-a481-2e3da84760ee']
guid_patterns = [('<SkinOrAvatarList id="53100" />', '<SkinOrAvatarList id="53107" />'), ('"skinId" value="53100"', '"skinId" value="53107"')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '533_HouYi/skill'
image_folder = 'Tasks'
required_image = '53309'
global_patterns = [('/53309/53309/', '/53309/')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '537_Trip/skill'
image_folder = 'Tasks'
required_image = '53799'
global_patterns = [('prefab_skill_effects/hero_skill_effects/537_Trip/53702/Trip_attack_spell01_Indicator', 'prefab_skill_effects/hero_skill_effects/537_Trip/Trip_attack_spell01_Indicator')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '538_Iggy/skill'
image_folder = 'Tasks'
required_image = '53802'
global_patterns = [('prefab_skill_effects/hero_skill_effects/538_Iggy/53802/Iggy_Spell3_Circle_01_E', 'prefab_skill_effects/hero_skill_effects/538_Iggy/Iggy_Spell3_Circle_01_E')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '544_Painter/skill'
image_folder = 'Tasks'
required_image = '54402'
global_patterns = [('54402/54402/', '54402/'), ('prefab_skill_effects/hero_skill_effects/544_Painter/54402/Painter_Atk4_blue', 'prefab_skill_effects/hero_skill_effects/544_Painter/Painter_Atk4_blue'), ('prefab_skill_effects/hero_skill_effects/544_Painter/54402/Painter_Atk4_red', 'prefab_skill_effects/hero_skill_effects/544_Painter/Painter_Atk4_red')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in guid_patterns: modified = re.sub(find_pat, rep_pat, modified, count=1)
                    content = content.replace(match, modified)
            for find_pat, rep_pat in global_patterns: content = re.sub(find_pat, rep_pat, content, count=0)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
dir_path = '599_LvMeng/skill'
target_files = ['A5.xml']
image_folder = 'Tasks'
required_image = '59901'
guids = ['412fec9c-89df-4580-9a38-9209b8d52d8c', '01200497-470d-4584-85d2-fe56fe452f32', '4621dc72-8071-4cf0-815e-233e64842172', '7db15684-292d-4933-8d74-302e2e715bfd']
patterns = [('<TemplateObject name="targetId" objectName="bullet3" id="5" isTemp="true" refParamName="" useRefParam="false" />', '<TemplateObject name="targetId" objectName="self" id="0" isTemp="true" refParamName="" useRefParam="false" />'), ('<TemplateObject name="objectSpaceId" objectName="bullet3" id="5" isTemp="true" refParamName="" useRefParam="false" />', '<TemplateObject name="objectSpaceId" objectName="self" id="0" isTemp="true" refParamName="" useRefParam="false" />')]
image_found = any((required_image in f for f in os.listdir(image_folder)))
if not image_found: print
else:
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            if file not in target_files: continue
            file_path = os.path.join(root, file)
            with open(file_path, 'rb') as f:
                if f.read(3) == b'"Jg': continue
            with open(file_path, 'r', encoding='ISO-8859-1', errors='ignore') as f: content = f.read()
            for guid in guids:
                track_pattern = f'(<Track[^>]+guid="{guid}"[^>]*>.*?</Track>)'
                matches = re.findall(track_pattern, content, flags=re.DOTALL)
                for match in matches:
                    modified = match
                    for find_pat, rep_pat in patterns:
                        if find_pat in modified:
                            print
                            modified = modified.replace(find_pat, rep_pat)
                    content = content.replace(match, modified)
            with open(file_path, 'wb') as f: f.write(content.replace('\n', '\r\n').encode('ISO-8859-1'))
    print
base_folder = '.'
image_folder = 'Tasks'

def get_skin_ids():
    skin_ids = set()
    for filename in os.listdir(image_folder):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):
            match = re.match('(\\d{3})', filename)
            if match: skin_ids.add(match.group(1))
    return skin_ids

def get_skill_folders(hero_list, skin_ids):
    folders = []
    for hero_name in hero_list:
        match = re.match('(\\d{3})_', hero_name)
        if match and match.group(1) in skin_ids:
            skill_folder = os.path.join(base_folder, hero_name, 'skill')
            if os.path.exists(skill_folder): folders.append(skill_folder)
    return folders

def main():
    hero_list = heroes
    skin_ids = get_skin_ids()
    skill_folders = get_skill_folders(hero_list, skin_ids)
    print
    for folder in skill_folders: print
    for folder in skill_folders:
        xml_files = glob.glob(os.path.join(folder, '*.xml'))
        for xml_file in xml_files:
            try:
                tree = ET.parse(xml_file)
                root = tree.getroot()
                track_order = {}
                for idx, track in enumerate(root.findall('.//Track')):
                    guid = track.get('guid')
                    if guid and guid not in track_order: track_order[guid] = idx
                for elem in root.iter():
                    elem_id = elem.get('id')
                    elem_guid = elem.get('guid')
                    if elem_id is not None and elem_guid in track_order: elem.set('id', str(track_order[elem_guid]))
                tree.write(xml_file, encoding='utf-8', xml_declaration=True)
                print
            except ET.ParseError: print
            except Exception as e: print
    print
databin_prepare()
if __name__ == '__main__': main()
FILE = 'Databin/Client/Actor/heroSkin.bytes'
IMAGE_DIR = 'Tasks'
SKIN_EDIT = {11620: {'Share_11620.jpg': 'Share_11620_2.jpg', '11620.jpg': '11620_2.jpg', '3011620': '3011620_2', '3011620.jpg': '3011620_2.jpg', '3011620head.jpg': '3011620_2head.jpg', 'BG_Commons_01/BG_Commons_01_Platform': 'BG_DaoFengJiNiang_11621/BG_yinyingzhishou_01_platform'}, 15412: {'3015412_B43_1.jpg': '3015412.jpg'}, 13311: {'Share_13311.jpg': 'Share_13311_2.jpg', '13311.jpg': '13311_2.jpg', '3013311': '3013311_2', '3013311.jpg': '3013311_2.jpg', '3013311head.jpg': '3013311_2head.jpg', 'BG_Commons_01/BG_Commons_01_Platform': "BG_DiRenJie_13312_T3/BG_yinyingzhishou_01_platform'"}, 16707: {'Share_16707.jpg': 'Share_16707_2.jpg', '16707.jpg': '16707_2.jpg', '3016707': '3016707_2', '3016707.jpg': '3016707_2.jpg', '3016707head.jpg': '3016707_2head.jpg', 'BG_Commons_01/BG_Commons_01_Platform': "BG_wukongjuexing2/BG_wukongjuexing2_Platform'"}}

def get_skin_ids():
    skins = []
    if not os.path.exists(IMAGE_DIR): return skins
    for img in os.listdir(IMAGE_DIR):
        name, ext = os.path.splitext(img)
        if ext.lower() in ['.jpg', '.png']:
            if name.isdigit(): skins.append(int(name))
    return skins

def replace_string(block, old, new):
    old_b = old.encode()
    new_b = new.encode()
    pos = 0
    while True:
        pos = block.find(old_b, pos)
        if pos == -1: break
        len_pos = pos - 4
        if len_pos >= 0:
            old_len = struct.unpack('<I', block[len_pos:len_pos + 4])[0]
            if old_len == len(old_b) + 1:
                new_len = len(new_b) + 1
                block[len_pos:len_pos + 4] = struct.pack('<I', new_len)
                end = pos + old_len
                block[pos:end] = new_b + b'\x00'
                ui.info(f'แทนที่ข้อความ: {old} → {new}')
        pos += len(old_b)
    return block

def edit_skin_block(data, skin_id):
    if skin_id not in SKIN_EDIT: return data
    hero_id = int(str(skin_id)[:3])
    skin_hex = struct.pack('<I', skin_id)
    hero_hex = struct.pack('<I', hero_id)
    pattern = skin_hex + hero_hex
    pos = data.find(pattern)
    if pos == -1:
        ui.warn(f'ไม่พบบล็อกสกิน {skin_id} ใน heroSkin.bytes', FILE)
        return data
    start = pos - 4
    old_size = struct.unpack('<I', data[start:start + 4])[0]
    block = bytearray(data[start:start + old_size])
    for old, new in SKIN_EDIT[skin_id].items():
        if old.encode() in block: block = replace_string(block, old, new)
        else: ui.warn(f'ไม่พบข้อความในบล็อกสกิน: {old}', FILE)
    new_size = len(block)
    block[0:4] = struct.pack('<I', new_size)
    data = data[:start] + bytes(block) + data[start + old_size:]
    return data

def main():
    if not os.path.exists(FILE):
        ui.error('ไม่พบไฟล์ heroSkin', FILE)
        return
    with open(FILE, 'rb') as f: data = f.read()
    skin_ids = get_skin_ids()
    if not skin_ids:
        ui.warn('ไม่พบรูปสกินในโฟลเดอร์', IMAGE_DIR)
        return
    for skin_id in skin_ids: data = edit_skin_block(data, skin_id)
    with open(FILE, 'wb') as f: f.write(data)
    ui.info('แก้ heroSkin.bytes เสร็จ', FILE)
databin_prepare()
if __name__ == '__main__': main()
folder_path = os.path.join(DevicePath, 'Tasks')
filenames = [f for f in os.listdir(folder_path) if f.endswith('.jpg')]
databin_prepare()
ui.stage('แก้ Databin (HeroSkin / Shop / Sound)')
tasklist = []
for filename in filenames:
    HEROID = int(filename[:filename.index('.')]) // 100 * 100
    SKINID = int(filename[:filename.index('.')])
    tasklist.append((HEROID, SKINID, True, True))

class BaseInfo:
    def __init__(self): return
    def skinpos(self, type: object, heroid: int, skinid: int): return type(str(heroid)[0:3] + str(int(str(skinid), base=10) % 100 + 1))
    def evopos(self, id: int=None):
        evos = []
        if id is not None: return evos[id]
        return evos
    def GenerateID(self, heroid: int, skinid: int, start: int=1, stop: int=21):
        sp = [str(skinid // 100) + str(i) for i in range(start, stop)]
        sid = [str(heroid // 100) + str(i) if i >= 10 else str(heroid + i) for i in range(start, stop)]
        return sp + sid

class Databin(BaseInfo):
    def __init__(self):
        self.__preset = {'HeroSkin': ('/Actor/heroSkin.bytes', (4, 4, 0, 4, 0, 0, 4, 109, 12, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 0, 2, 2, 99, 99), self.heroskin, 0, None, None), 'HeroSkinShop': ('/Shop/HeroSkinShop.bytes', (4, 4, 0, 4, 0, 0, 4, 109, 12, 75, 9, 30), self.heroskinshop, 0, None, None), 'BattleBank': ('/Sound/BattleBank.bytes', (4, 0, 4, 4, 4, 4, 6, 0, 6), self.battlebank, 2, (0, 1), None), 'ChatSound': ('/Sound/ChatSound.bytes', (4, 0, 4, 4, 4, 4, 6, 0, 6), self.chatsound, 2, (0, 1), None), 'HeroSound': ('/Sound/HeroSound.bytes', (4, 0, 4, 4, 4, 4, 6, 0, 6), self.herosound, 2, (0, 1), None), 'LobbyBank': ('/Sound/LobbyBank.bytes', (4, 0, 4, 4, 4, 4, 6, 0, 6), self.lobbybank, 2, (0, 1), None), 'LobbySound': ('/Sound/LobbySound.bytes', (4, 0, 4, 4, 4, 4, 6, 0, 6), self.lobbysound, 2, (0, 1), None), 'skillmark': ('/Skill/skillmark.bytes', (4, 4, 0, 0, 0, 4, 1, 4, 4, 4, 4, 4, 4, 4, 4, 1, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 29), self.skillmark, 0, None, (0, 3)), 'liteBulletCfg': ('/Skill/liteBulletCfg.bytes', (4, 1, 0, 4, 2, 2, 2, 1, 4, 2, 2, 2, 14, 2, 2, 2, 0), self.litebulletcfg, 0, None, (0, 3))}
        self.__check = (['BattleBank', 'ChatSound', 'HeroSound', 'LobbyBank', 'LobbySound'], ['HeroSkin', 'HeroSkinShop', 'skillmark', 'liteBulletCfg'])
        self.__background = {}
        self.__backgroundhead = {}
        self.__notier = []
        self.__novoice = []
        self.__nosound = []
        self.replace = Replace()
    def automodify(self, tasklist, rootpath, outputrootpath='', onlysound=False):
        self.__novoice = []
        tmplist = self.__check[0] + self.__check[1] if not onlysound else self.__check[0]
        for key in tmplist:
            tmpset = self.__preset[key]
            tmpfilename = rootpath + '/Databin/Client/' + tmpset[0]
            if os.path.exists(tmpfilename):
                if outputrootpath == '' or outputrootpath == rootpath: self.modify(tmpfilename, tmpset[1], tasklist, tmpset[2], tmpset[3], tmpfilename, tmpset[4], tmpset[5])
                else:
                    tmpfilename = '/Databin/Client/' + tmpset[0]
                    self.modify(rootpath + tmpfilename, tmpset[1], tasklist, tmpset[2], tmpset[3], outputrootpath + tmpfilename, tmpset[4], tmpset[5])
            else: self.__novoice.append(tmpset[0])
        return (self.__nosound, self.__novoice)
    def skillmark(self, dic, struct, task):
        if task[2]:
            strheroid = str(task[1])[0:3]
            heroid = int(strheroid)
            if heroid in dic:
                newlists = []
                modifycot = 0
                for lists in dic[heroid]:
                    lists = self.UnpackElement(lists, struct)
                    for i in range(17, 27):
                        tmp = self.replace.skilleffect(task[1], lists[i])
                        if tmp is not None:
                            lists[i] = tmp
                            modifycot += 1
                    newlists.append(self.PackElement(lists, struct))
                if modifycot == 0: return 0
                dic[heroid] = newlists
            else: return 0
        else: return 0
    def litebulletcfg(self, dic, struct, task):
        if task[2]:
            strheroid = str(task[1])[0:3]
            heroid = int(strheroid)
            if heroid in dic:
                modifycot = 0
                newlists = []
                for lists in dic[heroid]:
                    lists = self.UnpackElement(lists, struct)
                    tmp = self.replace.skilleffect(task[1], lists[16])
                    if tmp is not None:
                        lists[16] = tmp
                        modifycot += 1
                    newlists.append(self.PackElement(lists, struct))
                if modifycot == 0: return 0
                dic[heroid] = newlists
            else: return 0
        else: return 0
    def __split(self, string: str, sep: str='/', id: int=None):
        splt = string.split(sep)
        return splt[id] if id is not None else splt
    def evoInfo(self, skinpos, lists):
        fmt = ['_2.', 'jpg']
        struct = (24, 0, 0, 28)
        start, stop = (9, len(lists[9:]) + 8)
        lists[34] = self.__background[skinpos]
        for i in range(start, stop):
            if type(lists[i]) == str and len(lists[i]) > 0:
                tmp = self.__split(lists[i], '.')
                if fmt[1] in tmp: lists[i] = tmp[0] + ''.join(fmt)
            elif i == stop - 1:
                list1 = self.UnpackElement(lists[i], struct)
                for j in range(1, 3):
                    tmp = self.__split(list1[j], '.')
                    list1[j] = tmp[0] + ''.join(fmt)
                lists[i] = self.PackElement(list1, struct)
        return lists
    def evoInfoshop(self, skinpos, lists):
        struct = (3, 0, 87)
        list1 = self.UnpackElement(lists[7], struct)
        list1[1] = 'EVO5new.png'
        lists[7] = b'\x00\x00\x01' + self.PackElement(list1, struct)[struct[0]:]
        return lists
    def evoInfoshop_2(self, skinpos, lists):
        if skinpos == 15413: return lists
        struct = (3, 0, 87)
        list1 = self.UnpackElement(lists[7], struct)
        list1[1] = 'EVO5new.png'
        lists[7] = b'\x00\x00\x01' + self.PackElement(list1, struct)[struct[0]:]
        return lists
    def heroskin(self, dic, struct, task):
        skinpos = self.skinpos(int, task[0], task[1])
        list1 = self.UnpackElement(dic[task[1]][0], struct)
        list2 = self.UnpackElement(dic[task[1]][0], struct)
        heroid = str(task[1])[0:3]
        skinid = str(task[1])[3:5]
        iskinid = int(0)
        if task[1] in []:
            list1[0] = task[0]
            list1[1] = int(heroid)
            list1[3] = iskinid
            list1[5] = '30' + heroid + '0'
        else:
            list1[0] = task[0]
            list1[1] = int(heroid)
            list1[3] = int(skinid)
            list1[5] = '30' + heroid + '0'
            list2[3] = iskinid
        if skinpos in self.evopos(): list1 = self.evoInfo_2(skinpos, list1)
        dic[task[0]] = [self.PackElement(list1, struct)]
        dic[task[1]] = [self.PackElement(list2, struct)]
    def heroskinshop(self, dic, struct, task):
        try:
            skinpos = self.skinpos(int, task[0], task[1])
            list1 = self.UnpackElement(dic[task[1]][0], struct)
            list2 = self.UnpackElement(dic[task[1]][0], struct)
            heroid = str(task[1])[0:3]
            skinid = str(task[1])[3:5]
            iskinid = int(0)
            list1[0] = task[0]
            list1[1] = int(heroid)
            list1[3] = iskinid
            if task[1] in list_skins_evo: list1 = self.evoInfoshop(skinpos, list1)
            dic[task[0]] = [self.PackElement(list1, struct)]
            dic[task[1]] = [self.PackElement(list2, struct)]
        except KeyError: self.__notier.append(str(task[1]))
    def chatsound(self, dic, struct, task):
        del dic[task[0]]
        newlist = []
        for lis in dic[task[1]]:
            list1 = self.UnpackElement(lis, struct)
            list1[2] = task[0]
            list1[0] = int(str(task[0]) + str(list1[0])[5:])
            newlist.append(self.PackElement(list1, struct))
        dic[task[1]] = newlist
    def herosound(self, dic, struct, task):
        del dic[task[0]]
        newlist = []
        for lis in dic[task[1]]:
            list1 = self.UnpackElement(lis, struct)
            list1[2] = task[0]
            list1[0] = int(str(task[0]) + str(list1[0])[5:])
            newlist.append(self.PackElement(list1, struct))
        dic[task[1]] = newlist
    def lobbysound(self, dic, struct, task):
        del dic[task[0]]
        newlist = []
        for lis in dic[task[1]]:
            list1 = self.UnpackElement(lis, struct)
            list1[2] = task[0]
            list1[0] = int(str(task[0]) + str(list1[0])[5:])
            newlist.append(self.PackElement(list1, struct))
        dic[task[1]] = newlist
    def battlebank(self, dic, struct, task):
        if task[2]:
            del dic[task[0]]
            newlist = []
            if len(dic[task[1]]) == 1: self.__novoice.append(task[1])
            for lis in dic[task[1]]:
                list1 = self.UnpackElement(lis, struct)
                list1[2] = task[0]
                newlist.append(self.PackElement(list1, struct))
            dic[task[1]] = newlist
        else: return 0
    def lobbybank(self, dic, struct, task):
        if task[2]:
            del dic[task[0]]
            newlist = []
            if len(dic[task[1]]) == 1: self.__novoice.append(task[1])
            for lis in dic[task[1]]:
                list1 = self.UnpackElement(lis, struct)
                list1[2] = task[0]
                newlist.append(self.PackElement(list1, struct))
            dic[task[1]] = newlist
        else: return 0
    def __GetInt(self, byt): return int.from_bytes(byt, 'little')
    def __GetString(self, byt, start):
        st = start + 4
        ofs = self.__GetInt(byt[start:st])
        start = st + ofs
        strii = byt[st:start - 1].decode()
        return (start, strii)
    def __ByteInt(self, num, cot): return num.to_bytes(cot, byteorder='little')
    def __GetString(self, byt, start):
        st = start + 4
        ofs = self.__GetInt(byt[start:st])
        start = st + ofs
        strii = byt[st:start - 1].decode()
        return (start, strii)
    def __ByteInt(self, num, cot): return num.to_bytes(cot, byteorder='little')
    def __GetString(self, byt, start):
        st = start + 4
        ofs = self.__GetInt(byt[start:st])
        start = st + ofs
        strii = byt[st:start - 1].decode()
        return (start, strii)
    def __ByteInt(self, num, cot): return num.to_bytes(cot, byteorder='little')
    def UnpackElement(self, bin, struct):
        start = 4
        ele = []
        for i in struct:
            if i == 0:
                start, stri = self.__GetString(bin, start)
                ele.append(stri)
            elif i < 5 and i > 0:
                ele.append(self.__GetInt(bin[start:start + i]))
                start += i
            elif i > 4:
                ele.append(bin[start:start + i])
                start += i
        return ele
    def testfunc(self, dic, struct, task): self.PackElement(self.UnpackElement(dic[task][0], struct), struct)
    def PackElement(self, lists, struct):
        for i in range(0, len(lists)):
            if struct[i] == 0: lists[i] = self.__ByteString(lists[i])
            elif type(lists[i]) == int: lists[i] = self.__ByteInt(lists[i], struct[i])
        con = b''.join(lists)
        return self.__ByteInt(len(con), 4) + con
    def __ByteString(self, stri):
        strii = stri.encode()
        strii = self.__ByteInt(len(strii) + 1, 4) + strii + b'\x00'
        return strii
    def modify(self, filepath, struct, tasklist, func, point, outputpath, ismodify=None, cut=None):
        __checkeffect = False
        for ch in tasklist:
            if ch[2]: __checkeffect = True
        if __checkeffect is False: return None
        strucount = 0
        optimistruct = []
        if point != 0:
            for i in range(0, point):
                if struct[i] == 0:
                    if strucount != 0: optimistruct.append(strucount)
                    optimistruct.append(0)
                    strucount = 0
                else: strucount += struct[i]
        bin = open(filepath, 'rb')
        bin.seek(8, 0)
        header = [self.__GetInt(bin.read(4)), self.__GetInt(bin.read(4))]
        bin.seek(96, 0)
        header.append(bin.read(32))
        bin.seek(140, 0)
        dic = {}
        for count in range(0, header[1]):
            ofs = bin.read(4)
            conten = bin.read(self.__GetInt(ofs))
            idnum = 0
            if point != 0:
                for i in optimistruct:
                    if i == 0: idnum += self.__GetInt(conten[idnum:idnum + 4]) + 4
                    else: idnum += i
            if cut == None: skinid1 = self.__GetInt(conten[idnum:idnum + struct[point]])
            else: skinid1 = int(str(self.__GetInt(conten[idnum:idnum + struct[point]]))[cut[0]:cut[1]])
            if skinid1 in dic: dic[skinid1].append(ofs + conten)
            else: dic.update({skinid1: [ofs + conten]})
        bin.close()
        if outputpath == '': outputpath = filepath
        filechange = False
        for task in tasklist:
            isskinexist = True
            if ismodify is not None:
                for i in ismodify:
                    if task[i] not in dic: isskinexist = False
            if isskinexist:
                result = func(dic, struct, task)
                if result is None: filechange = True
                elif result != 0: pass
        if filechange:
            lens = 0
            for key in dic:
                lens += len(dic[key])
                dic[key] = b''.join(dic[key])
            with open(outputpath, 'wb') as f: f.write(b'MSES\x07\x00\x00\x00' + self.__ByteInt(header[0], 4) + self.__ByteInt(lens, 4) + b'a' * 32 + b'\x00' * 16 + b'UTF-8' + b'\x00' * 27 + header[2] + b'\x00' * 4 + b'\x8c' + b'\x00' * 7 + b''.join(list(dic.values())))

class Replace:
    def __init__(self): self.__svfx = re.compile('prefab_skill_effects/hero_skill_effects/(.*?)/(.*?)', re.I)
    def skilleffect(self, skinid, string):
        result, count = self.__svfx.subn('prefab_skill_effects/hero_skill_effects/\\1/' + str(skinid) + '/\\2', string)
        if count > 0: return result
databin_prepare()
if __name__ == '__main__':
    rootpath = os.path.join(DevicePath).replace('\\', '/')
    DB = Databin()
    novoice, nosound = DB.automodify(tasklist, rootpath)
src_folder = os.path.dirname(os.path.abspath(__file__))
dst_folder = os.path.join(src_folder, 'Ages', 'Prefab_Characters', 'Prefab_Hero')
if not os.path.exists(dst_folder): os.makedirs(dst_folder)
for filename in os.listdir(src_folder):
    if filename[:3].isdigit() and filename[3] == '_':
        src = os.path.join(src_folder, filename)
        dst = os.path.join(dst_folder, filename)
        shutil.move(src, dst)
original_location = os.path.join(DevicePath, 'AssetRefs')
current_location = os.path.join(DevicePath, 'Ages', 'Prefab_Characters', 'Prefab_Hero')
task_folder = os.path.join(DevicePath, 'Tasks')
for file_name in os.listdir(task_folder):
    if file_name.endswith('.jpg'):
        hero_id = file_name.split('.')[0][:3]
        binary_file = hero_id + '_AssetRef.bytes'
        for hero_folder in os.listdir(current_location):
            if hero_folder.startswith(hero_id + '_'):
                if os.path.isfile(os.path.join(current_location, hero_folder, 'skill', binary_file)):
                    shutil.move(os.path.join(current_location, hero_folder, 'skill', binary_file), os.path.join(original_location, binary_file))
                    break
        else: print
ui.stage('บีบอัด Actor_xxx_Actions')
step_skill_recompress()
step_extra_actions()
destination_folder = ActorActions_folder
for subfolder in os.listdir(ActorActions_folder):
    subfolder_path = os.path.join(ActorActions_folder, subfolder)
    if not os.path.isdir(subfolder_path): continue
    hero_id = subfolder.split('_')[0]
    zip_file_path = os.path.join(destination_folder, f'Actor_{hero_id}_Actions.pkg.bytes')
    k_pack_actions(subfolder_path, subfolder, zip_file_path)
    shutil.rmtree(subfolder_path)
databin_prepare()
ui.stage('แก้ organSkin.bytes')
script_directory = os.path.dirname(os.path.abspath(__file__))
folder_path = os.path.join(DevicePath, 'Tasks')
filenames = [f for f in os.listdir(folder_path) if f.endswith('.jpg')]
binary_file_path = os.path.join(DevicePath, 'Databin', 'Client', 'Actor', 'organSkin.bytes')
def perform_search_replace(binary_data, search_data, replace_data): return binary_data.replace(search_data, replace_data)
with open(binary_file_path, 'rb') as file: binary_data = file.read()
_organ_before = binary_data
binary_data = k_organ_patch(binary_data, k_task_skins())
_ORGAN_EDITED = binary_data != _organ_before
if _ORGAN_EDITED:
    ui.editing(binary_file_path, 'แก้ organSkin.bytes', force=True)
    with open(binary_file_path, 'wb') as file: file.write(binary_data)
else: ui.info('organSkin.bytes ไม่มีส่วนที่ต้องแก้ → จะลบออกก่อนบีบอัด', binary_file_path)
IMAGE_DIR = 'Tasks'
HEROSKIN_BYTES = os.path.join(DevicePath, 'Databin', 'Client', 'Actor', 'heroSkin.bytes')
RES_SKIN_BYTES = os.path.join(DevicePath, 'Databin', 'Client', 'Huanhua', 'ResSkinExclusiveBattleEffectCfg.bytes')
COMMON_DIR = 'Ages/CommonActions/commonresource'
BACK_XML = os.path.join(COMMON_DIR, 'Back.xml')
HASTE_XMLS = [os.path.join(COMMON_DIR, 'HasteE1.xml'), os.path.join(COMMON_DIR, 'HasteE1_leave.xml')]
BACK_TRACK_GUIDS = ['b9729512-4050-459e-9644-dc609c2a3a1f', '28dbc769-e471-407e-8108-9012ecf910d8']
HASTE_TRACK_GUID = '412ea073-5944-46e4-ae5e-3037e855fda7'
ICON_KEYS_BACK = (b'Skin_Icon_BackToTown', b'Skin_Icon_Animation')
def skinid_to_dec_bytes(skinid: str) -> bytes: return struct.pack('<I', int(skinid))

def skin_exists_in_heroskin(skinid: str, icon_keys) -> bool:
    if not os.path.exists(HEROSKIN_BYTES): return False
    with open(HEROSKIN_BYTES, 'rb') as f: data = f.read()
    skin_bytes = skinid_to_dec_bytes(skinid)
    pos = data.find(skin_bytes)
    if pos == -1 or pos < 4: return False
    length = int.from_bytes(data[pos - 4:pos - 2], 'little')
    if length <= 0: return False
    block_start = pos - 4
    block_end = block_start + length
    if block_end > len(data): return False
    block = data[block_start:block_end]
    return any((key in block for key in icon_keys))

def skin_exists_in_res_skin(skinid: str) -> bool:
    if not os.path.exists(RES_SKIN_BYTES): return False
    with open(RES_SKIN_BYTES, 'rb') as f: data = f.read()
    return skinid_to_dec_bytes(skinid) in data
skin_ids_back = []
skin_ids_haste = []
if os.path.isdir(IMAGE_DIR):
    for file in os.listdir(IMAGE_DIR):
        name, ext = os.path.splitext(file)
        if not (name.isdigit() and ext.lower() in ('.png', '.jpg', '.jpeg', '.webp')): continue
        base_id = str(int(name) // 100 * 100)
        if skin_exists_in_heroskin(name, ICON_KEYS_BACK): skin_ids_back.append(base_id)
        if skin_exists_in_res_skin(name): skin_ids_haste.append(base_id)
skin_ids_back = sorted(set(skin_ids_back))
skin_ids_haste = sorted(set(skin_ids_haste))
if skin_ids_back and os.path.exists(BACK_XML):
    with open(BACK_XML, 'r', encoding='utf-8') as f: back_xml = f.read()
    for guid in BACK_TRACK_GUIDS:
        pattern = f'(<Track\\s+[^>]*guid="{re.escape(guid)}"[^>]*>)([\\s\\S]*?)(</Track>)'
        for m in reversed(list(re.finditer(pattern, back_xml))):
            open_tag, body, close_tag = m.groups()
            insert = ''
            for sid in skin_ids_back:
                if f'<SkinOrAvatarList id="{sid}"/>' not in body: insert += f'      <SkinOrAvatarList id="{sid}"/>\n'
            if insert: back_xml = back_xml[:m.start()] + open_tag + body.rstrip() + '\n' + insert + close_tag + back_xml[m.end():]
    with open(BACK_XML, 'w', encoding='utf-8') as f: f.write(back_xml)
    print
for haste_file in HASTE_XMLS:
    if not (skin_ids_haste and os.path.exists(haste_file)): continue
    with open(haste_file, 'r', encoding='utf-8') as f: xml = f.read()
    pattern_open = f'<Track\\s+([^>]*guid="{re.escape(HASTE_TRACK_GUID)}"[^>]*)>'
    for m in reversed(list(re.finditer(pattern_open, xml))):
        attrs = m.group(1)
        if 'SkinAvatarFilterType=' not in attrs: xml = xml[:m.start()] + f'<Track {attrs} SkinAvatarFilterType="11">' + xml[m.end():]
    pattern_block = f'(<Track\\s+[^>]*guid="{re.escape(HASTE_TRACK_GUID)}"[^>]*>)([\\s\\S]*?)(</Track>)'
    for m in reversed(list(re.finditer(pattern_block, xml))):
        open_tag, body, close_tag = m.groups()
        insert = ''
        for sid in skin_ids_haste:
            if f'<SkinOrAvatarList id="{sid}"/>' not in body: insert += f'      <SkinOrAvatarList id="{sid}"/>\n'
        if insert: xml = xml[:m.start()] + open_tag + body.rstrip() + '\n' + insert + close_tag + xml[m.end():]
    with open(haste_file, 'w', encoding='utf-8') as f: f.write(xml)
    print
print
SPECIAL_EFFECT_PATH = {'16707': 'Prefab_Skill_Effects/Component_Effects/16707/16707_5'}
SKIP_SKINS = {'13215'}

def get_hero_name(skin_id):
    hero_code = skin_id[:3]
    for hero in heroes:
        if hero.startswith(hero_code): return hero.split('_', 1)[1]
    return 'UNKNOWN_HERO'
hero_skin_path = os.path.join(DevicePath, 'Databin', 'Client', 'Actor', 'heroSkin.bytes')
def skinid_to_bytes(skinid: str) -> bytes: return struct.pack('<I', int(skinid))

def skin_has_icons(skinid: str, icon_keys) -> bool:
    if not os.path.exists(hero_skin_path): return False
    try:
        with open(hero_skin_path, 'rb') as f: data = f.read()
        skin_id_bytes = skinid_to_bytes(skinid)
        offset = 0
        while offset + 6 < len(data):
            length = int.from_bytes(data[offset:offset + 4], 'little')
            if length <= 0 or offset + length > len(data):
                offset += 1
                continue
            block = data[offset:offset + length]
            if skin_id_bytes in block:
                if any((icon in block for icon in icon_keys)): return True
            offset += length
        return False
    except: return False

def find_condition_id_for_skin(base_path, skin_id):
    back_xml_path = os.path.join(base_path, 'Ages', 'CommonActions', 'commonresource', 'Back.xml')
    count = 0
    try:
        with open(back_xml_path, 'r', encoding='ISO-8859-1') as file:
            for line in file:
                if '</Track>' in line.strip(): count += 1
    except FileNotFoundError: return 1
    return count

def update_file(file_path, skin_id, hero_name, hero_id, condition_id):
    with open(file_path, 'r', encoding='ISO-8859-1') as file: content = file.readlines()
    target_index = -1
    for i, line in enumerate(content):
        if '</Action>' in line:
            target_index = i
            break
    if target_index == -1: raise Exception('❌ ไม่พบ </Action>')
    hero_prefix = hero_id[:3]
    effect_path = SPECIAL_EFFECT_PATH.get(skin_id, f'prefab_skill_effects/hero_skill_effects/{hero_prefix}_{hero_name}/{skin_id}')
    track_template = f'    <Track trackName="{skin_id}_huijidi_01" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">\n        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false" />\n        <String name="resourceName" value="{effect_path}/huijidi_01.prefab" refParamName="" useRefParam="true" />\n      </Event>\n      <SkinOrAvatarList id="{hero_id}"/>\n    </Track>\n    <Track trackName="{skin_id}_huicheng_tongyong_01" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">\n        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false" />\n        <String name="resourceName" value="{effect_path}/huicheng_tongyong_01.prefab" refParamName="" useRefParam="true" />\n        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="{hero_id}"/>\n    </Track>\n'
    content.insert(target_index, track_template + '\n')
    with open(file_path, 'w', encoding='ISO-8859-1') as file: file.writelines(content)

def main():
    task_folder = os.path.join(DevicePath, 'Tasks')
    back_xml_path = os.path.join(DevicePath, 'Ages', 'CommonActions', 'commonresource', 'Back.xml')
    ICON_KEYS = (b'Skin_Icon_BackToTown', b'Skin_Icon_Animation')
    for filename in os.listdir(task_folder):
        skin_id, ext = os.path.splitext(filename)
        if ext.lower() not in ['.jpg', '.png']: continue
        if skin_id in SKIP_SKINS:
            print
            continue
        hero_name = get_hero_name(skin_id)
        if hero_name == 'UNKNOWN_HERO':
            print
            continue
        if not skin_has_icons(skin_id, ICON_KEYS):
            print
            continue
        hero_id = skin_id[:3] + '00'
        condition_id = find_condition_id_for_skin(DevicePath, skin_id)
        print
        update_file(back_xml_path, skin_id, hero_name, hero_id, condition_id)
databin_prepare()
if __name__ == '__main__': main()

def get_hero_name(skin_id):
    hero_code = skin_id[:3]
    for hero in heroes:
        if hero.startswith(hero_code): return hero.split('_', 1)[1]
    return 'UNKNOWN_HERO'
RES_SKIN_BYTES = os.path.join(DevicePath, 'Databin', 'Client', 'Huanhua', 'ResSkinExclusiveBattleEffectCfg.bytes')
def skinid_to_dec_bytes(skinid: str) -> bytes: return struct.pack('<I', int(skinid))

def skin_exists_in_res_skin(skinid: str) -> bool:
    if not os.path.exists(RES_SKIN_BYTES):
        print
        return False
    with open(RES_SKIN_BYTES, 'rb') as f: data = f.read()
    return data.find(skinid_to_dec_bytes(skinid)) != -1
track_template = '    <Track trackName="SKINID_HasteE1_FX" eventType="TriggerParticle" guid="412ea073-5944-46e4-ae5e-3037e855fda7" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n      <Event eventName="TriggerParticle" time="0.000" length="5.000" isDuration="true" guid="81cc2363-5270-4ebf-8d63-ee953436ade7">\n        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/HERONAME/SKINID/jiasu_tongyong_01.prefab" refParamName="" useRefParam="false" />\n        <Vector3 name="bindPosOffset" x="0.000" y="0.700" z="-0.600" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="HEROID"/>\n    </Track>\n'
track_template_leave = '    <Track trackName="SKINID_HasteE1L_FX" eventType="TriggerParticle" guid="412ea073-5944-46e4-ae5e-3037e855fda7" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n      <Event eventName="TriggerParticle" time="0.000" length="5.000" isDuration="true" guid="33d560cb-4b84-4eaa-a851-e57d7a7de1c7">\n        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/HERONAME/SKINID/jiasu_tongyong_01" refParamName="" useRefParam="false" />\n        <Vector3 name="bindPosOffset" x="0.000" y="0.700" z="-0.600" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="HEROID"/>\n    </Track>\n'
SPECIAL_JIASU_MAP = {'53806': 'Iggy_sprint_HD', '15009': 'T2_Spint', '19908': 'EF_19908_Li_sprint_loop', '19016': 'ZhuGeLiang_sprint_01_7s', '52414': '52414_Capheny_sprint_loop'}
SKIP_HASTE_E1 = {'0000', '0001'}
SKIP_HASTE_E1_LEAVE = {'53806', '19016'}

def update_file(file_path, skin_id, hero_name, hero_id, template):
    with open(file_path, 'r', encoding='ISO-8859-1') as file: content = file.readlines()
    target_index = -1
    for i, line in enumerate(content):
        if '</Action>' in line:
            target_index = i
            break
    if target_index == -1: raise Exception(f'❌ ไม่พบ </Action> ใน {file_path}')
    new_track = template.replace('SKINID', skin_id)
    new_track = new_track.replace('HERONAME', f'{hero_id[:3]}_{hero_name}')
    new_track = new_track.replace('HEROID', hero_id)
    effect_name = SPECIAL_JIASU_MAP.get(skin_id, 'jiasu_tongyong_01')
    new_track = new_track.replace('jiasu_tongyong_01', effect_name)
    content.insert(target_index, new_track)
    with open(file_path, 'w', encoding='ISO-8859-1') as file: file.writelines(content)

def main():
    task_folder = os.path.join(DevicePath, 'Tasks')
    target_path = os.path.join(DevicePath, 'Ages', 'CommonActions', 'commonresource', 'HasteE1.xml')
    target_path_leave = os.path.join(DevicePath, 'Ages', 'CommonActions', 'commonresource', 'HasteE1_leave.xml')
    for filename in os.listdir(task_folder):
        skin_id, ext = os.path.splitext(filename)
        if ext.lower() not in ['.jpg', '.png']: continue
        hero_name = get_hero_name(skin_id)
        if hero_name == 'UNKNOWN_HERO':
            print
            continue
        if not skin_exists_in_res_skin(skin_id):
            print
            continue
        hero_id = skin_id[:3] + '00'
        if skin_id not in SKIP_HASTE_E1: update_file(target_path, skin_id, hero_name, hero_id, track_template)
        else: print
        if skin_id not in SKIP_HASTE_E1_LEAVE: update_file(target_path_leave, skin_id, hero_name, hero_id, track_template_leave)
        else: print
        print
databin_prepare()
if __name__ == '__main__': main()

def get_hero_name(skin_id):
    hero_code = skin_id[:3]
    for hero in heroes:
        if hero.startswith(hero_code): return hero.split('_', 1)[1]
    return 'UNKNOWN_HERO'
counter = 33

def update_file(file_path, skin_id, hero_name, hero_id):
    global counter
    with open(file_path, 'r', encoding='ISO-8859-1') as file: content = file.readlines()
    target_line = '</Action>'
    target_index = -1
    for i, line in enumerate(content):
        if target_line in line: target_index = i
    if target_index == -1: raise Exception(f'Track with name {target_line} not found')
    track_template_B = '    <Track trackName="CheckSkinIdTick0" eventType="CheckSkinIdTick" guid="HEROID" enabled="true" refParamName="" useRefParam="false" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Event eventName="CheckSkinIdTick" time="0.000" isDuration="false">\n\t\t\t\t<TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n\t\t\t\t<int name="skinId" value="HEROID" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bEqual" value="true" refParamName="" useRefParam="false"/>\n\t\t\t\t<bool name="bSkipLogicCheck" value="false" refParamName="" useRefParam="false"/>\n\t\t\t</Event>\n\t\t</Track>\n\t\t<Track trackName="TriggerParticle0" eventType="TriggerParticle" guid="77d39648-6e5b-4870-a944-6382e429132e" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n\t\t\t<Condition id="CONDITION_ID" guid="HEROID" status="true" />\n\t\t\t<Event eventName="TriggerParticle" time="0.000" length="1.000" isDuration="true" guid="b08bf4c8-fba6-422c-8e06-ca38089b25fa">\n\t\t\t\t<TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />\n\t\t\t\t<String name="resourceName" value="prefab_skill_effects/hero_skill_effects/HERONAME/SKINID/T2_run_low" refParamName="effectPath" useRefParam="false" />\n\t\t\t\t<Vector3i name="scalingInt" x="1" y="1" z="1" refParamName="" useRefParam="false" />\n\t\t\t\t<String name="syncAnimationName" value="" refParamName="" useRefParam="false" />\n\t\t\t\t<String name="customTagName" value="" refParamName="" useRefParam="false" />\n\t\t\t</Event>\n\t\t</Track>\n'
    new_track_B = track_template_B.replace('HEROID', hero_id)
    new_track_B = new_track_B.replace('HERONAME', f'{hero_id[:3]}_{hero_name}')
    new_track_B = new_track_B.replace('SKINID', skin_id)
    new_track_B = new_track_B.replace('CONDITION_ID', str(counter))
    content.insert(target_index, new_track_B)
    with open(file_path, 'w', encoding='ISO-8859-1') as file: file.writelines(content)
    counter += 1
    if counter > 200: counter = 1

def main():
    task_folder = os.path.join(DevicePath, 'Tasks')
    skin_list_folder = os.path.join(DevicePath, '.รวม', '.SKINSLIST', 'a15009')
    target_folder = os.path.join(DevicePath, 'Ages', 'CommonActions', 'commonresource')
    for filename in os.listdir(task_folder):
        task_id, ext = os.path.splitext(filename)
        hero_name = get_hero_name(task_id)
        if hero_name == 'UNKNOWN_HERO':
            print
            continue
        hero_id = task_id[:3] + '00'
        target_path = os.path.join(target_folder, 'DanceBullet.xml')
        skin_list_filename = task_id + '.jpg'
        skin_list_path = os.path.join(skin_list_folder, skin_list_filename)
        if os.path.exists(skin_list_path): update_file(target_path, task_id, hero_name, hero_id)
databin_prepare()
if __name__ == '__main__': main()
file_paths = [os.path.join('Ages', 'CommonActions', 'commonresource', 'Back.xml'), os.path.join('Ages', 'CommonActions', 'commonresource', 'HasteE1.xml'), os.path.join('Ages', 'CommonActions', 'commonresource', 'HasteE1_leave.xml')]
replacements = [{'pattern': '<Track trackName="11123_huijidi_01".*?</Track>\\s*<Track trackName="11123_huicheng_tongyong_01".*?</Track>', 'replacement': '<Track trackName="11123_huijidi_01" eventType="TriggerParticleTick" guid="32efafdd-9e25-403d-b6cb-312f53d1015d" enabled="true" useRefParam="false" refParamName="" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="b5c47270-93e1-4271-a105-fac7b3573de2">\n        <TemplateObject name="targetId" objectName="None" id="-1" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="born_back_reborn/huijidi_01" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/111_sunshangxiang/11123/huijidi_01" refParamName="" useRefParam="false"/>\n        <float name="lifeTime" value="5.000" refParamName="" useRefParam="false"/>\n        <Vector3i name="scalingInt" x="10000" y="10000" z="10000" refParamName="" useRefParam="false"/>\n        <bool name="bUseHeroLocalForward" value="true" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="11100"/>\n    </Track>\n    <Track trackName="11123_huicheng_tongyong_01" eventType="TriggerParticle" guid="97e5b1d4-41f5-454b-a880-11e09cab3a5f" enabled="true" useRefParam="false" refParamName="" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="54e3e056-cf6f-4e43-bb57-36d3c0c71f65">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="prefab_skill_effects/tongyong_effects/tongyong_hurt/born_back_reborn/huicheng_tongyong_01" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/111_sunshangxiang/11123/huicheng_tongyong_01" refParamName="" useRefParam="false"/>\n        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>\n        <Vector3i name="scalingInt" x="10000" y="10000" z="10000" refParamName="" useRefParam="false"/>\n        <bool name="bEnableOptCull" value="false" refParamName="" useRefParam="false"/>\n        <bool name="bTrailProtect" value="true" refParamName="" useRefParam="false"/>\n        <String name="syncAnimationName" value="" refParamName="" useRefParam="false"/>\n        <bool name="bApplySpecialEffect" value="true" refParamName="" useRefParam="false"/>\n        <bool name="bOnlySetAlpha" value="true" refParamName="" useRefParam="false"/>\n        <String name="customTagName" value="" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="11100"/>\n    </Track>'}, {'pattern': '<Track trackName="19908_huijidi_01".*?</Track>\\s*<Track trackName="19908_huicheng_tongyong_01".*?</Track>', 'replacement': '<Track trackName="19908_huijidi_01" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="10" guid="29633672-e4f4-4822-9ccf-8f8a0d673f12" status="false" />\n      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">\n        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/199_Li/19908/huijidi_01.prefab" refParamName="" useRefParam="true"/>\n      </Event>\n      <SkinOrAvatarList id="19900"/>\n    </Track>\n    <Track trackName="19908_huicheng_tongyong_01" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="10" guid="29633672-e4f4-4822-9ccf-8f8a0d673f12" status="false" />\n      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">\n        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/199_Li/19908/huicheng_tongyong_01.prefab" refParamName="" useRefParam="true"/>\n        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="19900"/>\n    </Track>\n    <Track trackName="19908_huijidi_02" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="10" guid="29633672-e4f4-4822-9ccf-8f8a0d673f12" status="true" />\n      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">\n        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/199_Li/19908/huijidi_02.prefab" refParamName="" useRefParam="true"/>\n      </Event>\n      <SkinOrAvatarList id="19900"/>\n    </Track>\n    <Track trackName="19908_huicheng_tongyong_02" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="10" guid="29633672-e4f4-4822-9ccf-8f8a0d673f12" status="true" />\n      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">\n        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/199_Li/19908/huicheng_tongyong_02.prefab" refParamName="" useRefParam="true"/>\n        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="19900"/>\n    </Track>'}, {'pattern': '<Track trackName="15412_huijidi_01".*?</Track>\\s*<Track trackName="15412_huicheng_tongyong_01".*?</Track>', 'replacement': '<Track trackName="15412_huijidi_01" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="3" guid="54bef446-7cce-4539-97a8-9a0cbd37563d" status="true"/>\n      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">\n        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/154_HuaMuLan/15412/huijidi_01.prefab" refParamName="" useRefParam="true"/>\n      </Event>\n      <SkinOrAvatarList id="15400"/>\n    </Track>\n    <Track trackName="15412_huicheng_tongyong_01" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="3" guid="54bef446-7cce-4539-97a8-9a0cbd37563d" status="true"/>\n      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">\n        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/154_HuaMuLan/15412/huicheng_tongyong_01.prefab" refParamName="" useRefParam="true"/>\n        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="15400"/>\n    </Track>\n    <Track trackName="15412_personality_01" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="3" guid="54bef446-7cce-4539-97a8-9a0cbd37563d" status="true"/>\n      <Event eventName="TriggerParticle" time="0.000" length="8.333" isDuration="true" guid="08b0db5c-b086-4656-abf8-3a80aebaddf2">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/154_HuaMuLan/15412/Huicheng_ personality_01.prefab" refParamName="" useRefParam="true"/>\n        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>\n        <Vector3i name="scalingInt" x="10000" y="10000" z="10000" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="15400"/>\n    </Track>\n    <Track trackName="15412_huijidi_01_r" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="3" guid="54bef446-7cce-4539-97a8-9a0cbd37563d" status="false"/>\n      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">\n        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/154_HuaMuLan/15412/huijidi_01_r.prefab" refParamName="" useRefParam="true"/>\n      </Event>\n      <SkinOrAvatarList id="15400"/>\n    </Track>\n    <Track trackName="15412_huicheng_tongyong_01_r" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="3" guid="54bef446-7cce-4539-97a8-9a0cbd37563d" status="false"/>\n      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">\n        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/154_HuaMuLan/15412/huicheng_tongyong_01_r.prefab" refParamName="" useRefParam="true"/>\n        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="15400"/>\n    </Track>\n    <Track trackName="15412_personality_01_r" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="3" guid="54bef446-7cce-4539-97a8-9a0cbd37563d" status="false"/>\n      <Event eventName="TriggerParticle" time="0.000" length="8.333" isDuration="true" guid="08b0db5c-b086-4656-abf8-3a80aebaddf2">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/154_HuaMuLan/15412/Huicheng_ personality_01_r.prefab" refParamName="" useRefParam="true"/>\n        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>\n        <Vector3i name="scalingInt" x="10000" y="10000" z="10000" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="15400"/>\n    </Track>'}, {'pattern': '<Track trackName="53806_HasteE1_FX".*?</Track>', 'replacement': '<Track trackName="53806_Iggy_sprint_start" eventType="TriggerParticle" guid="412ea073-5944-46e4-ae5e-3037e855fda7" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n      <Event eventName="TriggerParticle" time="0.000" length="1.250" isDuration="true" guid="33d560cb-4b84-4eaa-a851-e57d7a7de1c7">\n        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/538_Iggy/53806/Iggy_sprint_start" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="53800"/>\n    </Track>\n    <Track trackName="53806_Iggy_sprint" eventType="TriggerParticle" guid="412ea073-5944-46e4-ae5e-3037e855fda7" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n      <Event eventName="TriggerParticle" time="1.250" length="3.000" isDuration="true" guid="33d560cb-4b84-4eaa-a851-e57d7a7de1c7">\n        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/538_Iggy/53806/Iggy_sprint_HD" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="53800"/>\n    </Track>\n    <Track trackName="53806_Iggy_sprint_end" eventType="TriggerParticle" guid="412ea073-5944-46e4-ae5e-3037e855fda7" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n      <Event eventName="TriggerParticle" time="4.000" length="5.000" isDuration="true" guid="33d560cb-4b84-4eaa-a851-e57d7a7de1c7">\n        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/538_Iggy/53806/Iggy_sprint_end" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="53800"/>\n    </Track>'}, {'pattern': '<Track trackName="11620_huijidi_01".*?</Track>\\s*<Track trackName="11620_huicheng_tongyong_01".*?</Track>', 'replacement': '<Track trackName="11620_huijidi_01" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">\n        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false" />\n        <String name="resourceName" value="prefab_skill_effects/component_effects/11620/11620_5_3/huijidi_01" refParamName="" useRefParam="true" />\n      </Event>\n      <SkinOrAvatarList id="11600"/>\n    </Track>\n    <Track trackName="11620_huicheng_tongyong_01" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">\n        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false" />\n        <String name="resourceName" value="prefab_skill_effects/component_effects/11620/11620_5_3/huicheng_tongyong_01" refParamName="" useRefParam="true" />\n        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="11600"/>\n    </Track>\n    <Track trackName="11620_PlayAnimDuration" eventType="PlayAnimDuration" guid="d35930a9-97ab-40fb-ad8a-909a1bd34a6e" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n    <Event eventName="PlayAnimDuration" time="0.000" length="7.000" isDuration="true" guid="1a41ab72-56d1-491a-9817-c34ff85a7c30">\n    <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n    <String name="clipName" value="11620/Awaken/Home" refParamName="" useRefParam="false"/>\n    <int name="layer" value="5" refParamName="" useRefParam="false"/>\n    <bool name="bLoop" value="true" refParamName="" useRefParam="false"/>\n    <float name="crossFadeTime" value="0.100" refParamName="" useRefParam="false"/>\n    <bool name="alwaysAnimate" value="true" refParamName="" useRefParam="false"/>\n    </Event>\n    <SkinOrAvatarList id="11600"/>\n    </Track>\n    <Track trackName="11620_PlayAnimDuration" eventType="PlayAnimDuration" guid="42b8cbc8-586c-4c90-931e-6bfc7d88885d" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n    <Event eventName="PlayAnimDuration" time="7.000" length="1.500" isDuration="true" guid="7479f531-128b-4ca2-aebc-0d3ab7ffc7b1">\n    <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>\n    <String name="clipName" value="11620/Awaken/Gohome" refParamName="" useRefParam="false"/>\n    <int name="layer" value="5" refParamName="" useRefParam="false"/>\n    <bool name="alwaysAnimate" value="true" refParamName="" useRefParam="false"/>\n    </Event>\n    <SkinOrAvatarList id="11600"/>\n    </Track>\n    <Track trackName="PlayAnimDuration0" eventType="PlayAnimDuration" guid="b370cde0-135a-4674-9c66-ff9dd825b5e5" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Event eventName="PlayAnimDuration" time="9.000" length="1.000" isDuration="true">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="clipName" value="11620/Awaken/Dance16_Sprint" refParamName="" useRefParam="false" />\n        <int name="layer" value="5" refParamName="" useRefParam="false" />\n        <bool name="alwaysAnimate" value="true" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="11600" />\n    </Track>\n    <Track trackName="PlayAnimDuration0" eventType="PlayAnimDuration" guid="b370cde0-135a-4674-9c66-ff9dd825b5e5" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Event eventName="PlayAnimDuration" time="9.000" length="1.000" isDuration="true">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="clipName" value="11620/Awaken/Dance16_Sprint_Idle" refParamName="" useRefParam="false" />\n        <int name="layer" value="5" refParamName="" useRefParam="false" />\n        <bool name="alwaysAnimate" value="true" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="11600" />\n    </Track>\n    <Track trackName="PlayAnimDuration0" eventType="PlayAnimDuration" guid="b370cde0-135a-4674-9c66-ff9dd825b5e5" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Event eventName="PlayAnimDuration" time="9.000" length="1.000" isDuration="true">\n        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="clipName" value="11620/Awaken/Dance16_Sprint_end" refParamName="" useRefParam="false" />\n        <int name="layer" value="5" refParamName="" useRefParam="false" />\n        <bool name="alwaysAnimate" value="true" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="11600" />\n    </Track>'}, {'pattern': '<Track trackName="11620_HasteE1_FX".*?</Track>', 'replacement': '<Track trackName="ChangeAnimDuration0" eventType="ChangeAnimDuration" guid="ea003467-1765-42ab-b54c-a0bcf1f591ce" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Event eventName="ChangeAnimDuration" time="0.000" length="5.000" isDuration="true">\n        <TemplateObject name="targetId" objectName="target" id="1" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="originalAnimName" value="Run" refParamName="" useRefParam="false" />\n        <String name="changedAnimName" value="11620/Awaken/Dance16_Sprint" refParamName="" useRefParam="false" />\n        <bool name="bDontChangeIfNotExist" value="true" refParamName="" useRefParam="false" />\n        <bool name="bChangeRunAnimBaseSpeed" value="true" refParamName="" useRefParam="false" />\n        <float name="runAnimBaseSpeed" value="0.700" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="11600" />\n    </Track>\n    <Track trackName="ChangeAnimDuration0" eventType="ChangeAnimDuration" guid="236535a1-e044-430b-b91d-906fe6ad9f80" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Event eventName="ChangeAnimDuration" time="0.000" length="5.000" isDuration="true">\n        <TemplateObject name="targetId" objectName="target" id="1" isTemp="false" refParamName="" useRefParam="false" />\n        <String name="originalAnimName" value="Idle" refParamName="" useRefParam="false" />\n        <String name="changedAnimName" value="11620/Awaken/Dance16_Sprint_Idle" refParamName="" useRefParam="false" />\n        <bool name="bDontChangeIfNotExist" value="true" refParamName="" useRefParam="false" />\n        <bool name="bChangeRunAnimBaseSpeed" value="true" refParamName="" useRefParam="false" />\n        <float name="runAnimBaseSpeed" value="0.700" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="11600" />\n    </Track>'}, {'pattern': '<Track trackName="13314_HasteE1_FX".*?</Track>', 'replacement': '<Track trackName="13314_EF_13314_DiRenJie_sprint_start" eventType="TriggerParticle" guid="412ea073-5944-46e4-ae5e-3037e855fda7" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n      <Event eventName="TriggerParticle" time="0.000" length="1.000" isDuration="true" guid="33d560cb-4b84-4eaa-a851-e57d7a7de1c7">\n        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/133_DiRenJie/13314/EF_13314_DiRenJie_sprint_start" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="13300"/>\n    </Track>\n    <Track trackName="13314_EF_13314_DiRenJie_sprint" eventType="TriggerParticle" guid="412ea073-5944-46e4-ae5e-3037e855fda7" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n      <Event eventName="TriggerParticle" time="1.000" length="3.500" isDuration="true" guid="33d560cb-4b84-4eaa-a851-e57d7a7de1c7">\n        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/133_DiRenJie/13314/EF_13314_DiRenJie_sprint_loop" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="13300"/>\n    </Track>\n    <Track trackName="13314_EF_13314_DiRenJie_sprint_end" eventType="TriggerParticle" guid="412ea073-5944-46e4-ae5e-3037e855fda7" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n      <Event eventName="TriggerParticle" time="4.000" length="5.000" isDuration="true" guid="33d560cb-4b84-4eaa-a851-e57d7a7de1c7">\n        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/133_DiRenJie/13314/EF_13314_DiRenJie_sprint_end" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="13300"/>\n    </Track>'}, {'pattern': '<Track trackName="51015_huijidi_01".*?</Track>\\s*<Track trackName="51015_huicheng_tongyong_01".*?</Track>', 'replacement': '<Track trackName="51015_huijidi_01" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="39" guid="f0265a9e-6e5b-4d95-b3bd-7d932a05882b" status="false"/>\n      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">\n        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/510_Liliana/51015/huijidi_01.prefab" refParamName="" useRefParam="true"/>\n      </Event>\n      <SkinOrAvatarList id="51000"/>\n    </Track>\n    <Track trackName="51015_huicheng_tongyong_01" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="39" guid="f0265a9e-6e5b-4d95-b3bd-7d932a05882b" status="false"/>\n      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">\n        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/510_Liliana/51015/huicheng_tongyong_01.prefab" refParamName="" useRefParam="true"/>\n        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="51000"/>\n    </Track>\n    <Track trackName="51015_huijidi_02" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="39" guid="f0265a9e-6e5b-4d95-b3bd-7d932a05882b" status="true"/>\n      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">\n        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/510_Liliana/51015/huijidi_02.prefab" refParamName="" useRefParam="true"/>\n      </Event>\n      <SkinOrAvatarList id="51000"/>\n    </Track>\n    <Track trackName="51015_huicheng_tongyong_02" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="39" guid="f0265a9e-6e5b-4d95-b3bd-7d932a05882b" status="true"/>\n      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">\n        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/510_Liliana/51015/huicheng_tongyong_02.prefab" refParamName="" useRefParam="true"/>\n        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="51000"/>\n    </Track>'}, {'pattern': '<Track trackName="17106_huijidi_01".*?</Track>\\s*<Track trackName="17106_huicheng_tongyong_01".*?</Track>', 'replacement': '    <Track trackName="CheckSkillCombineConditionDuration0" eventType="CheckSkillCombineConditionDuration" guid="b267c617-2f19-487c-b272-7cee49e7c2aa" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">\n     <Event eventName="CheckSkillCombineConditionDuration" time="0.000" length="7.000" isDuration="true" guid="a86fc380-f146-4338-ab9d-9089461c7a43">\n     <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />\n     <int name="skillCombineId" value="171900" refParamName="" useRefParam="false" />\n     <Enum name="checkOPType" value="3" refParamName="" useRefParam="false" />\n     <int name="skillCombineLevel" value="1" refParamName="" useRefParam="false" />\n     </Event>\n     </Track>\n     <Track trackName="TriggerParticle0" eventType="TriggerParticle" guid="8d7d44fd-62fa-4b58-b473-9f603053239d" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n     <Condition id="0" guid="b267c617-2f19-487c-b272-7cee49e7c2aa" status="true" />\n     <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="bef7397c-8c43-4ebf-8430-e2fade278da6">\n     <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />\n     <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />\n     <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/171_ZhangFei/17106/ZhangFei_Huicheng_tongyong_02_Bone_Gu03.prefab" refParamName="" useRefParam="false" />\n     <String name="bindPointName" value="Bone_Gu03" refParamName="" useRefParam="false" />\n     </Event>\n     <SkinOrAvatarList id="17100"/>\n     </Track>\n     <Track trackName="TriggerParticle0" eventType="TriggerParticle" guid="63ea4315-cf17-43d1-8b83-663b4792168a" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n     <Condition id="0" guid="b267c617-2f19-487c-b272-7cee49e7c2aa" status="true" />\n     <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="62f2d14c-c209-441b-9087-c530e192af14">\n     <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />\n     <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />\n     <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/171_ZhangFei/17106/ZhangFei_Huicheng_tongyong_01.prefab" refParamName="" useRefParam="false" />\n     </Event>\n     <SkinOrAvatarList id="17100"/>\n     </Track>\n     <Track trackName="TriggerParticleTick1" eventType="TriggerParticleTick" guid="2c65e287-794f-41ea-80cc-d234b0ca3c4b" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n     <Condition id="0" guid="b267c617-2f19-487c-b272-7cee49e7c2aa" status="true" />\n     <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="96e2c4e7-52aa-4a63-81a8-9c06ad366695">\n     <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />\n     <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />\n     <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/171_ZhangFei/17106/ZhangFei_huijidi_01.prefab" refParamName="" useRefParam="false" />\n     </Event>\n     <SkinOrAvatarList id="17100"/>\n     </Track>\n     <Track trackName="TriggerParticle0" eventType="TriggerParticle" guid="9952cb48-8cb1-453d-8cf4-f4b0d943d083" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n     <Condition id="0" guid="b267c617-2f19-487c-b272-7cee49e7c2aa" status="false" />\n     <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="0e3b89ab-f496-403b-bf75-c9896288c843">\n     <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />\n     <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />\n     <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/171_ZhangFei/17106/ZhangFei_Huicheng_tongyong_02.prefab" refParamName="" useRefParam="false" />\n     </Event>\n     <SkinOrAvatarList id="17100"/>\n     </Track>\n     <Track trackName="TriggerParticleTick1" eventType="TriggerParticleTick" guid="00f24da1-d7ae-45b4-906d-d29ef1ab0fba" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n     <Condition id="0" guid="b267c617-2f19-487c-b272-7cee49e7c2aa" status="false" />\n     <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="56378a64-90b5-47d9-9fb1-86c10a2b0432">\n     <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />\n     <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />\n     <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/171_ZhangFei/17106/ZhangFei_huijidi_02.prefab" refParamName="" useRefParam="false" />\n     </Event>\n     <SkinOrAvatarList id="17100"/>\n     </Track>'}, {'pattern': '<Track trackName="15217_huijidi_01".*?</Track>\\s*<Track trackName="15217_huicheng_tongyong_01".*?</Track>', 'replacement': '<Track trackName="15217_huijidi_01" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="10" guid="0cd08efb-40aa-426c-a00a-14bb61956df9" status="false" />\n      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">\n        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/152_WangZhaoJun/15217/huijidi_01.prefab" refParamName="" useRefParam="true"/>\n      </Event>\n      <SkinOrAvatarList id="15200"/>\n    </Track>\n    <Track trackName="15217_huicheng_tongyong_01" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="10" guid="0cd08efb-40aa-426c-a00a-14bb61956df9" status="false" />\n      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">\n        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/152_WangZhaoJun/15217/huicheng_tongyong_01.prefab" refParamName="" useRefParam="true"/>\n        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="15200"/>\n    </Track>\n    <Track trackName="15217_huijidi_02" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="10" guid="0cd08efb-40aa-426c-a00a-14bb61956df9" status="true" />\n      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">\n        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/152_WangZhaoJun/15217/huijidi_02.prefab" refParamName="" useRefParam="true"/>\n      </Event>\n      <SkinOrAvatarList id="15200"/>\n    </Track>\n    <Track trackName="15217_huicheng_tongyong_02" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="10" guid="0cd08efb-40aa-426c-a00a-14bb61956df9" status="true" />\n      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">\n        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/152_WangZhaoJun/15217/huicheng_tongyong_02.prefab" refParamName="" useRefParam="true"/>\n        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="15200"/>\n    </Track>'}, {'pattern': '<Track trackName="15009_HasteE1_FX".*?</Track>', 'replacement': '<Track trackName="15009" eventType="TriggerParticle" guid="412ea073-5944-46e4-ae5e-3037e855fda7" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n      <Event eventName="TriggerParticle" time="0.000" length="5.000" isDuration="true" guid="33d560cb-4b84-4eaa-a851-e57d7a7de1c7">\n        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/150_HanXin/15009/T2_Spint.prefab" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="15000"/>\n    </Track>'}, {'pattern': '<Track trackName="15009_HasteE1L_FX".*?</Track>', 'replacement': '<Track trackName="15009" eventType="TriggerParticle" guid="412ea073-5944-46e4-ae5e-3037e855fda7" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n      <Event eventName="TriggerParticle" time="0.000" length="5.000" isDuration="true" guid="33d560cb-4b84-4eaa-a851-e57d7a7de1c7">\n        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/150_HanXin/15009/T2_Spint.prefab" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="15000"/>\n    </Track>'}, {'pattern': '<Track trackName="16707_HasteE1_FX".*?</Track>', 'replacement': '<Track trackName="16707_HasteE1_FX" eventType="TriggerParticle" guid="412ea073-5944-46e4-ae5e-3037e855fda7" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n      <Event eventName="TriggerParticle" time="0.000" length="5.000" isDuration="true" guid="33d560cb-4b84-4eaa-a851-e57d7a7de1c7">\n        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="Prefab_Skill_Effects/Component_Effects/16707/16707_5/wukong_sprint_loop.prefab" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="16700"/>\n    </Track>'}, {'pattern': '<Track trackName="16707_HasteE1L_FX".*?</Track>', 'replacement': '<Track trackName="16707_HasteE1L_FX" eventType="TriggerParticle" guid="412ea073-5944-46e4-ae5e-3037e855fda7" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n      <Event eventName="TriggerParticle" time="0.000" length="5.000" isDuration="true" guid="33d560cb-4b84-4eaa-a851-e57d7a7de1c7">\n        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="Prefab_Skill_Effects/Component_Effects/16707/16707_5/wukong_sprint" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="16700"/>\n    </Track>\n    <Track trackName="SetAnimationParamsTick0" eventType="SetAnimationParamsTick" guid="878b1915-aa54-4182-a0bf-01021a093066" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n      <Event eventName="SetAnimationParamsTick" time="0.000" length="5.000" isDuration="true" guid="58114e55-f3b1-41d9-a34c-c105bd8abe1f">\n        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />\n        <Array name="intNames" refParamName="" useRefParam="false" type="String">\n          <String value="Art_AwakenLevel" />\n        </Array>\n        <Array name="intValues" refParamName="" useRefParam="false" type="int">\n          <int value="1" />\n        </Array>\n      </Event>\n      <SkinOrAvatarList id="16700"/>\n    </Track>'}, {'pattern': '<Track trackName="17108_huijidi_01".*?</Track>\\s*<Track trackName="17108_huicheng_tongyong_01".*?</Track>', 'replacement': '<Track trackName="17108_huijidi_01" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="10" guid="e7f7f5f5-db0d-43e3-8fbd-5ec3253ccf5c" status="false" />\n      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">\n        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/171_zhangfei/17108/huijidi_01.prefab" refParamName="" useRefParam="true"/>\n      </Event>\n      <SkinOrAvatarList id="17100"/>\n    </Track>\n    <Track trackName="17108_huicheng_tongyong_01" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="10" guid="e7f7f5f5-db0d-43e3-8fbd-5ec3253ccf5c" status="false" />\n      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">\n        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/171_zhangfei/17108/huicheng_tongyong_01.prefab" refParamName="" useRefParam="true"/>\n        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="17100"/>\n    </Track>\n    <Track trackName="17108_huijidi_02" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="10" guid="e7f7f5f5-db0d-43e3-8fbd-5ec3253ccf5c" status="true" />\n      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">\n        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/171_zhangfei/17108/EF_17108_zhangfei_huijidi_02.prefab" refParamName="" useRefParam="true"/>\n      </Event>\n      <SkinOrAvatarList id="17100"/>\n    </Track>\n    <Track trackName="17108_huicheng_tongyong_02" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="10" guid="e7f7f5f5-db0d-43e3-8fbd-5ec3253ccf5c" status="true" />\n      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">\n        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/171_zhangfei/17108/EF_17108_zhangfei_Huicheng_02.prefab" refParamName="" useRefParam="true"/>\n        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="17100"/>\n    </Track>'}, {'pattern': '<Track trackName="59501_huijidi_01".*?</Track>\\s*<Track trackName="59501_huicheng_tongyong_01".*?</Track>', 'replacement': '<Track trackName="人" eventType="CheckSkillCombineConditionTick" guid="8afaa2a1-e2fa-4360-a46b-8232b9b3b1bb" enabled="true" useRefParam="false" refParamName="" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Event eventName="CheckSkillCombineConditionTick" time="0.000" isDuration="false" guid="4a18918b-2110-4aeb-ad3f-6f0cfd5c8cbd">\n        <TemplateObject name="targetId" objectName="target" id="1" isTemp="false" refParamName="" useRefParam="false" />\n        <int name="skillCombineId" value="595425" refParamName="" useRefParam="false" />\n        <Enum name="checkOPType" value="5" EnumValue="大等于" refParamName="" useRefParam="false" />\n        <int name="skillCombineLevel" value="1" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="59500" />\n    </Track>\n    <Track trackName="光" eventType="CheckSkillCombineConditionTick" guid="d0e8dc95-ddbc-405f-819e-8b98e84a1978" enabled="true" useRefParam="false" refParamName="" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Event eventName="CheckSkillCombineConditionTick" time="0.000" isDuration="false" guid="6a6f2867-7188-48a9-be48-f77f0e3be6ca">\n        <TemplateObject name="targetId" objectName="target" id="1" isTemp="false" refParamName="" useRefParam="false" />\n        <int name="skillCombineId" value="595415" refParamName="" useRefParam="false" />\n        <Enum name="checkOPType" value="5" EnumValue="大等于" refParamName="" useRefParam="false" />\n        <int name="skillCombineLevel" value="1" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="59500" />\n    </Track>\n    <Track trackName="暗" eventType="CheckSkillCombineConditionTick" guid="52ab280d-eed6-41b8-8df3-27f7d3a8bdc0" enabled="true" useRefParam="false" refParamName="" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">\n      <Event eventName="CheckSkillCombineConditionTick" time="0.000" isDuration="false" guid="ab21875d-2801-4ba2-94d7-c3713b8fa92d">\n        <TemplateObject name="targetId" objectName="target" id="1" isTemp="false" refParamName="" useRefParam="false" />\n        <int name="skillCombineId" value="595425" refParamName="" useRefParam="false" />\n        <Enum name="checkOPType" value="5" EnumValue="大等于" refParamName="" useRefParam="false" />\n        <int name="skillCombineLevel" value="1" refParamName="" useRefParam="false" />\n      </Event>\n      <SkinOrAvatarList id="59500" />\n    </Track>\n    <Track trackName="59501_huijidi_01" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="10" guid="8afaa2a1-e2fa-4360-a46b-8232b9b3b1bb" status="false" />\n        <Condition id="10" guid="d0e8dc95-ddbc-405f-819e-8b98e84a1978" status="false" />\n      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">\n        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/595_LiXin/59501/huijidi_01.prefab" refParamName="" useRefParam="true"/>\n      </Event>\n      <SkinOrAvatarList id="59500"/>\n    </Track>\n    <Track trackName="59501_huicheng_tongyong_01" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="10" guid="8afaa2a1-e2fa-4360-a46b-8232b9b3b1bb" status="false" />\n        <Condition id="10" guid="d0e8dc95-ddbc-405f-819e-8b98e84a1978" status="false" />\n      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">\n        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/595_LiXin/59501/huicheng_tongyong_01.prefab" refParamName="" useRefParam="true"/>\n        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="59500"/>\n    </Track>\n    <Track trackName="59501_huijidi_02" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="10" guid="d0e8dc95-ddbc-405f-819e-8b98e84a1978" status="true" />\n      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">\n        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/595_LiXin/59501/huijidi_02.prefab" refParamName="" useRefParam="true"/>\n      </Event>\n      <SkinOrAvatarList id="59500"/>\n    </Track>\n    <Track trackName="59501_huicheng_tongyong_02" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="10" guid="d0e8dc95-ddbc-405f-819e-8b98e84a1978" status="true" />\n      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">\n        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/595_LiXin/59501/huicheng_tongyong_02.prefab" refParamName="" useRefParam="true"/>\n        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="59500"/>\n    </Track>\n    <Track trackName="59501_huijidi_03" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="10" guid="52ab280d-eed6-41b8-8df3-27f7d3a8bdc0" status="true" />\n      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">\n        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/595_LiXin/59501/huijidi_03.prefab" refParamName="" useRefParam="true"/>\n      </Event>\n      <SkinOrAvatarList id="59500"/>\n    </Track>\n    <Track trackName="59501_huicheng_tongyong_03" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">\n    \t<Condition id="10" guid="52ab280d-eed6-41b8-8df3-27f7d3a8bdc0" status="true" />\n      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">\n        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>\n        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>\n        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/595_LiXin/59501/huicheng_tongyong_03.prefab" refParamName="" useRefParam="true"/>\n        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>\n      </Event>\n      <SkinOrAvatarList id="59500"/>\n    </Track>'}]
for file_path in file_paths:
    if not os.path.exists(file_path):
        print
        continue
    with open(file_path, 'r', encoding='utf-8') as f: content = f.read()
    for rpl in replacements: content = re.sub(rpl['pattern'], rpl['replacement'], content, flags=re.DOTALL)
    with open(file_path, 'w', encoding='utf-8') as f: f.write(content)
    print
print
folder_path = 'Ages/CommonActions/commonresource'
xml_files = glob.glob(os.path.join(folder_path, '*.xml'))
for xml_file in xml_files:
    try:
        tree = ET.parse(xml_file)
        root = tree.getroot()
        track_order = {}
        for idx, track in enumerate(root.findall('.//Track')):
            guid = track.get('guid')
            if guid and guid not in track_order: track_order[guid] = idx
        for elem in root.iter():
            elem_id = elem.get('id')
            elem_guid = elem.get('guid')
            if elem_id is not None and elem_guid in track_order: elem.set('id', str(track_order[elem_guid]))
        tree.write(xml_file, encoding='utf-8', xml_declaration=True)
        print
    except ET.ParseError: print
    except Exception as e: print
print
ui.stage('จัดรูป CommonActions XML')
folder = 'Ages/CommonActions/commonresource'

def pretty_no_blank(xml_text):
    dom = minidom.parseString(xml_text)
    pretty = dom.toprettyxml(indent='  ')
    lines = [line for line in pretty.split('\n') if line.strip()]
    return '\n'.join(lines)
for fname in os.listdir(folder):
    if not fname.lower().endswith('.xml'): continue
    path = os.path.join(folder, fname)
    try:
        with open(path, 'r', encoding='ISO-8859-1') as f: xml_text = f.read()
        final_xml = pretty_no_blank(xml_text)
        with open(path, 'w', encoding='ISO-8859-1') as f: f.write(final_xml)
        print
    except Exception as e: print
ui.stage('บีบอัด CommonActions.pkg.bytes')
step_ca_compress()
source_folder = os.path.join(DevicePath, 'Ages', 'CommonActions')
destination_folder = os.path.join(DevicePath, 'Ages', 'Prefab_Characters', 'Prefab_Hero')
zip_file_name = 'CommonActions.pkg.bytes'
zip_path = os.path.join(destination_folder, zip_file_name)
with zipfile.ZipFile(zip_path, 'w', compression=zipfile.ZIP_STORED) as zip_file:
    for root, dirs, files in os.walk(source_folder):
        for file in files:
            full_path = os.path.join(root, file)
            arcname = os.path.relpath(full_path, source_folder)
            zip_file.write(full_path, arcname=arcname)
shutil.rmtree(source_folder)
ui.stage('AssetRefs : xml → bytes')
DIR_PATH = os.path.join(DevicePath, 'AssetRefs')
HERO_DIR_PATH = os.path.join(DIR_PATH, 'Hero')
EXT = ['bytes']
keep_mod_files = {}
for file in os.listdir(DIR_PATH): keep_mod_files[file] = os.path.getmtime(os.path.join(DIR_PATH, file))
for file in os.listdir(HERO_DIR_PATH): keep_mod_files[file] = os.path.getmtime(os.path.join(HERO_DIR_PATH, file))
for file in os.listdir(DIR_PATH):
    file_ext = file.split('.')[-1]
    if file_ext in EXT:
        byt = os.path.join(DIR_PATH, file)
        tree = ET.parse(byt)
        attr = b''
        byt = xml_to_bytes(tree.getroot())
        if not os.path.exists(HERO_DIR_PATH): os.makedirs(HERO_DIR_PATH)
        hero_file_path = os.path.join(HERO_DIR_PATH, file)
        if not os.path.exists(hero_file_path) or byt != open(hero_file_path, 'rb').read():
            f = open(hero_file_path, 'wb')
            f.write(byt)
            f.close()
        if keep_mod_files[file] < os.path.getmtime(os.path.join(DIR_PATH, file)): continue
        os.remove(os.path.join(DIR_PATH, file))
for file in os.listdir(HERO_DIR_PATH):
    if keep_mod_files[file] < os.path.getmtime(os.path.join(HERO_DIR_PATH, file)): continue
    os.remove(os.path.join(HERO_DIR_PATH, file))
step_assetrefs_recompress()
image_folder = os.path.join(DevicePath, 'Tasks')
script_root_path = os.path.join(DevicePath, 'Databin/Client/Motion/ResSkinMotionBaseCfg.bytes')
file_mod_Modtion = os.path.join(DevicePath, 'Databin/Client/Motion/ResSkinMotionBaseCfg.bytes')
skin_ids = []
if not os.path.exists(image_folder): print
else:
    for filename in os.listdir(image_folder):
        if filename.lower().endswith(('.jpg', '.png', '.jpeg', '.webp')):
            skin_id = os.path.splitext(filename)[0]
            if skin_id.isdigit() and len(skin_id) == 5: skin_ids.append(skin_id)
if not skin_ids: print
else:
    file_paths = [file_mod_Modtion, script_root_path]
    for skin_id in skin_ids:
        print
        all_ids = [skin_id[:3] + f'{i:02}' for i in range(99)]
        all_patterns = [bytes.fromhex(f'{hex(int(id_str))[2:].zfill(4)[2:4]}{hex(int(id_str))[2:].zfill(4)[0:2]}0000') for id_str in all_ids]
        for file_path in file_paths:
            print
            with open(file_path, 'rb') as file:
                file_start = file.read(140)
                all_codes = []
                while True:
                    segment_length = file.read(2)
                    if not segment_length or len(segment_length) < 2: break
                    segment_length_value = segment_length[0] + segment_length[1] * 256 + 2
                    code = segment_length + file.read(segment_length_value - 2)
                    if all_patterns[all_ids.index(skin_id)] in code: all_codes.append(code)
                    elif all_patterns[0] in code: all_codes.append(code)
            dance_codes = []
            dance_codes_database = []
            dance_codes_mod = []
            for code in all_codes:
                if code[0:2] in [b'6\x00', b'S\x00']: dance_codes_database.append(code)
                else:
                    dance_codes.append(code)
                    dance_codes_mod.append(code)
            if len(dance_codes_database) > 0:
                selected_dance_code = dance_codes_database[0]
                dance_mod_id = selected_dance_code[21:25]
                for i, code in enumerate(dance_codes):
                    for pattern in all_patterns:
                        position = code.find(pattern)
                        if position != -1:
                            code_to_replace = code[position + 4:position + 8]
                            code = code.replace(code_to_replace, dance_mod_id, 1)
                            break
                    dance_codes[i] = code
            else:
                for i, code in enumerate(dance_codes):
                    position_ref = code.find(all_patterns[all_ids.index(skin_id)])
                    if position_ref == -1: continue
                    dance_mod_id = code[position_ref + 4:position_ref + 8]
                    for pattern in all_patterns:
                        position = code.find(pattern)
                        if position != -1:
                            code_to_replace = code[position + 4:position + 8]
                            code = code.replace(code_to_replace, dance_mod_id, 1)
                            break
                    dance_codes[i] = code
            with open(file_path, 'rb') as file: content = file.read()
            for i in range(len(dance_codes_mod)): content = content.replace(dance_codes_mod[i], dance_codes[i], 1)
            if len(dance_codes) + len(dance_codes_database) == 0:
                for pattern in all_patterns: content = content.replace(pattern, b'00\x00\x00', 1)
            with open(file_path, 'wb') as file: file.write(content)
            print
image_folder = os.path.join(DevicePath, 'Tasks')
target_id = '11620'
found = any((target_id in name for name in os.listdir(image_folder)))
if found:
    sound_path = os.path.join(DevicePath, 'Databin', 'Client', 'Sound')
    with os.scandir(sound_path) as directory:
        for item in directory:
            if not item.name.startswith('.') and item.is_file():
                with open(item.path, 'rb') as file: result = file.read()
                result = result.replace(b'P-\x00', b'\x00\x00\x00')
                result = result.replace(b'\x15\xbb\x11', b'P-\x00')
                result = result.replace(b'\x16\xbb\x11', b'P-\x00')
                with open(item.path, 'wb') as newfile: newfile.write(result)
image_folder = os.path.join(DevicePath, 'Tasks')
target_id = '13311'
found = any((target_id in name for name in os.listdir(image_folder)))
if found:
    sound_path = os.path.join(DevicePath, 'Databin', 'Client', 'Sound')
    with os.scandir(sound_path) as directory:
        for item in directory:
            if not item.name.startswith('.') and item.is_file():
                with open(item.path, 'rb') as file: result = file.read()
                result = result.replace(b'\xf43\x00', b'\x00\x00\x00')
                result = result.replace(b'\xa0O\x14', b'\xf43\x00')
                result = result.replace(b'Play_DiRenJie_Voice_Move_Skin11_AW3\x00\x9fO\x14', b'Play_DiRenJie_Voice_Move_Skin11_AW3\x00\xf43\x00')
                result = result.replace(b'Play_DiRenJie_TiaoXin_Skin11_AW3\x00\x9fO\x14', b'Play_DiRenJie_TiaoXin_Skin11_AW3\x00\xf43\x00')
                result = result.replace(b'\x9fO\x14\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x00\x00\x00\x1e\x00\x00\x00Hero_DiRenJie_Skin_1331103_VO', b'\xf43\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x00\x00\x00\x1e\x00\x00\x00Hero_DiRenJie_Skin_1331103_VO')
                result = result.replace(b'\x9eO\x14\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x00\x00\x00\x1f\x00\x00\x00Hero_DiRenJie_Skin_1331102_SFX', b'\xf43\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x00\x00\x00\x1f\x00\x00\x00Hero_DiRenJie_Skin_1331102_SFX')
                result = result.replace(b'A\x00\x00\x00\x8c\x07\x02\x00\x19\x00\x00\x00Play_DiRenJie_Voice_Move\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x04\x03\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00', b'')
                with open(item.path, 'wb') as newfile: newfile.write(result)
    skill_path = os.path.join(DevicePath, 'Databin', 'Client', 'Skill')
    with os.scandir(skill_path) as directory:
        for item in directory:
            if not item.name.startswith('.') and item.is_file():
                with open(item.path, 'rb') as file: result = file.read()
                result = result.replace(b'\x89\x00\x00\x00\xf43\x00\x00\x00\x08\x00\x00\x00133a1b1\x00\x98:\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03K\x00\x00\x00prefab_skill_effects/hero_skill_effects/133_direnjie/13311/DiRenJie_fly_02\x00\x89\x00\x00\x00\xf53\x00\x00\x00\x08\x00\x00\x00133a2b1\x00\x98:\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03K\x00\x00\x00prefab_skill_effects/hero_skill_effects/133_direnjie/13311/DiRenJie_fly_02\x00\x9b\x00\x00\x00\xf63\x00\x00\x00\x08\x00\x00\x00133a3b1\x00\x98:\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03]\x00\x00\x00prefab_skill_effects/hero_skill_effects/133_direnjie/13311/direnjie_attack01_spell01_hongpai\x00\x9a\x00\x00\x00\xf73\x00\x00\x00\x08\x00\x00\x00133a4b1\x00\x98:\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03\\\x00\x00\x00prefab_skill_effects/hero_skill_effects/133_direnjie/13311/direnjie_attack01_spell01_lanpai\x00\x9c\x00\x00\x00\xf83\x00\x00\x00\x08\x00\x00\x00133a5b1\x00\x98:\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03^\x00\x00\x00prefab_skill_effects/hero_skill_effects/133_direnjie/13311/direnjie_attack01_spell01_huangpai\x00\x9b\x00\x00\x00\xf93\x00\x00\x00\x08\x00\x00\x00133s1b1\x00 N\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03]\x00\x00\x00prefab_skill_effects/hero_skill_effects/133_direnjie/13311/direnjie_attack01_spell01_hongpai\x00\x9c\x00\x00\x00\xfa3\x00\x00\x00\x08\x00\x00\x00133s2b1\x00 N\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03^\x00\x00\x00prefab_skill_effects/hero_skill_effects/133_direnjie/13311/direnjie_attack01_spell01_huangpai\x00', b'\x83\x00\x00\x00\xf43\x00\x00\x00\x08\x00\x00\x00133a1b1\x00\x98:\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03E\x00\x00\x00prefab_skill_effects/component_effects/13311/13311_5/DiRenJie_fly_02\x00\x83\x00\x00\x00\xf53\x00\x00\x00\x08\x00\x00\x00133a2b1\x00\x98:\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03E\x00\x00\x00prefab_skill_effects/component_effects/13311/13311_5/DiRenJie_fly_02\x00\x95\x00\x00\x00\xf63\x00\x00\x00\x08\x00\x00\x00133a3b1\x00\x98:\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03W\x00\x00\x00prefab_skill_effects/component_effects/13311/13311_5/direnjie_attack01_spell01_hongpai\x00\x94\x00\x00\x00\xf73\x00\x00\x00\x08\x00\x00\x00133a4b1\x00\x98:\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03V\x00\x00\x00prefab_skill_effects/component_effects/13311/13311_5/direnjie_attack01_spell01_lanpai\x00\x96\x00\x00\x00\xf83\x00\x00\x00\x08\x00\x00\x00133a5b1\x00\x98:\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03X\x00\x00\x00prefab_skill_effects/component_effects/13311/13311_5/direnjie_attack01_spell01_huangpai\x00\x95\x00\x00\x00\xf93\x00\x00\x00\x08\x00\x00\x00133s1b1\x00 N\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03W\x00\x00\x00prefab_skill_effects/component_effects/13311/13311_5/direnjie_attack01_spell01_hongpai\x00\x96\x00\x00\x00\xfa3\x00\x00\x00\x08\x00\x00\x00133s2b1\x00 N\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03X\x00\x00\x00prefab_skill_effects/component_effects/13311/13311_5/direnjie_attack01_spell01_huangpai\x00')
                with open(item.path, 'wb') as newfile: newfile.write(result)
    actor_path = os.path.join(DevicePath, 'Databin', 'Client', 'Actor')
    with os.scandir(actor_path) as directory:
        for item in directory:
            if not item.name.startswith('.') and item.is_file():
                with open(item.path, 'rb') as file: result = file.read()
                result = result.replace(b'\x12\x03\x00\x00\xf43\x00\x00\x85\x00\x00\x00\x14\x00\x00\x00F9B9135D9DECEB62_##\x00\x0b\x00\x00\x00\x14\x00\x00\x0075939F64822D8D0D_##\x00\x07\x00\x00\x00301330\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x00\x00\x00\x00\x10\x00\x00\x00Share_13311.jpg\x00\x10\x00\x00\x00Share_13311.jpg\x00\x10\x00\x00\x00Share_13311.jpg\x00\n\x00\x00\x0013311.jpg\x00\x05\x00\x00\x00\x10\x00\x00\x00Skin_Icon_Model\x00\x14\x00\x00\x00D1188909BCF1A796_##\x00\x10\x00\x00\x00Skin_Icon_Skill\x00\x14\x00\x00\x008771C9DA02F4FEA6_##\x00\x16\x00\x00\x00Skin_Icon_SoundEffect\x00\x14\x00\x00\x008D69A8C30826E8D2_##\x00\x13\x00\x00\x00Skin_Icon_Dialogue\x00\x14\x00\x00\x006740D42BD5B8DAF3_##\x00\x15\x00\x00\x00Skin_Icon_Atmosphere\x00\x14\x00\x00\x002231A8E028E42D2D_##\x00\x15\x00\x00\x00Skin_Icon_BackToTown\x00\x14\x00\x00\x00D74BB3893108A06A_##\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00%\x00\x00\x00BG_Commons_01/BG_Commons_01_Platform\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x01m\n\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0c\x00\x00\x003013311.jpg\x00\x10\x00\x00\x003013311head.jpg\x00\x01\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00', b'\x05\x03\x00\x00\xf43\x00\x00\x85\x00\x00\x00\x14\x00\x00\x00F9B9135D9DECEB62_##\x00\x0b\x00\x00\x00\x14\x00\x00\x0075939F64822D8D0D_##\x00\x07\x00\x00\x00301330\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x00\x00\x00\x00\x12\x00\x00\x00Share_13311_2.jpg\x00\x12\x00\x00\x00Share_13311_2.jpg\x00\x12\x00\x00\x00Share_13311_2.jpg\x00\x0c\x00\x00\x0013311_2.jpg\x00\x05\x00\x00\x00\x10\x00\x00\x00Skin_Icon_Model\x00\x14\x00\x00\x00D1188909BCF1A796_##\x00\x10\x00\x00\x00Skin_Icon_Skill\x00\x14\x00\x00\x008771C9DA02F4FEA6_##\x00\x16\x00\x00\x00Skin_Icon_SoundEffect\x00\x14\x00\x00\x008D69A8C30826E8D2_##\x00\x13\x00\x00\x00Skin_Icon_Dialogue\x00\x14\x00\x00\x006740D42BD5B8DAF3_##\x00\x15\x00\x00\x00Skin_Icon_Atmosphere\x00\x14\x00\x00\x002231A8E028E42D2D_##\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x003\x00\x00\x00BG_DiRenJie_13312_T3/BG_yinyingzhishou_01_platform\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x01x\n\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0e\x00\x00\x003013311_2.jpg\x00\x12\x00\x00\x003013311head_2.jpg\x00\x01\x00\x00\x00\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00')
                result = result.replace(b'\x13\x03\x00\x00\xff3\x00\x00\x85\x00\x00\x00\x14\x00\x00\x00F9B9135D9DECEB62_##\x00\x00\x00\x00\x00\x14\x00\x00\x0075939F64822D8D0D_##\x00\x08\x00\x00\x003013311\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x00\x00\x00\x00\x10\x00\x00\x00Share_13311.jpg\x00\x10\x00\x00\x00Share_13311.jpg\x00\x10\x00\x00\x00Share_13311.jpg\x00\n\x00\x00\x0013311.jpg\x00\x05\x00\x00\x00\x10\x00\x00\x00Skin_Icon_Model\x00\x14\x00\x00\x00D1188909BCF1A796_##\x00\x10\x00\x00\x00Skin_Icon_Skill\x00\x14\x00\x00\x008771C9DA02F4FEA6_##\x00\x16\x00\x00\x00Skin_Icon_SoundEffect\x00\x14\x00\x00\x008D69A8C30826E8D2_##\x00\x13\x00\x00\x00Skin_Icon_Dialogue\x00\x14\x00\x00\x006740D42BD5B8DAF3_##\x00\x15\x00\x00\x00Skin_Icon_Atmosphere\x00\x14\x00\x00\x002231A8E028E42D2D_##\x00\x15\x00\x00\x00Skin_Icon_BackToTown\x00\x14\x00\x00\x00D74BB3893108A06A_##\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00%\x00\x00\x00BG_Commons_01/BG_Commons_01_Platform\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x01m\n\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0c\x00\x00\x003013311.jpg\x00\x10\x00\x00\x003013311head.jpg\x00\x01\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00', b'\x08\x03\x00\x00\xff3\x00\x00\x85\x00\x00\x00\x14\x00\x00\x00F9B9135D9DECEB62_##\x00\x00\x00\x00\x00\x14\x00\x00\x0075939F64822D8D0D_##\x00\n\x00\x00\x003013311_1\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x00\x00\x00\x00\x12\x00\x00\x00Share_13311_2.jpg\x00\x12\x00\x00\x00Share_13311_2.jpg\x00\x12\x00\x00\x00Share_13311_2.jpg\x00\x0c\x00\x00\x0013311_2.jpg\x00\x05\x00\x00\x00\x10\x00\x00\x00Skin_Icon_Model\x00\x14\x00\x00\x00D1188909BCF1A796_##\x00\x10\x00\x00\x00Skin_Icon_Skill\x00\x14\x00\x00\x008771C9DA02F4FEA6_##\x00\x16\x00\x00\x00Skin_Icon_SoundEffect\x00\x14\x00\x00\x008D69A8C30826E8D2_##\x00\x13\x00\x00\x00Skin_Icon_Dialogue\x00\x14\x00\x00\x006740D42BD5B8DAF3_##\x00\x15\x00\x00\x00Skin_Icon_Atmosphere\x00\x14\x00\x00\x002231A8E028E42D2D_##\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x003\x00\x00\x00BG_DiRenJie_13312_T3/BG_yinyingzhishou_01_platform\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x01x\n\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0e\x00\x00\x003013311_2.jpg\x00\x12\x00\x00\x003013311head_2.jpg\x00\x01\x00\x00\x00\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00')
                with open(item.path, 'wb') as newfile: newfile.write(result)
    shop_path = os.path.join(DevicePath, 'Databin', 'Client', 'Shop')
    with os.scandir(shop_path) as directory:
        for item in directory:
            if not item.name.startswith('.') and item.is_file():
                with open(item.path, 'rb') as file: result = file.read()
                result = result.replace(b'"\x01\x00\x00\xf43\x00\x00\x85\x00\x00\x00\x14\x00\x00\x00D898FD6DC80FD88F_##\x00\x00\x00\x00\x00\x14\x00\x00\x0062C20D284D202339_##\x00\x14\x00\x00\x00105E41477A829A72_##\x00\x01\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x0c\x00\x00\x00EVO1new.png\x00\x00\x00\x14\x00\x00\x0064A20BE482EC7A50_##\x00\x01\x0e\x01\x00\x00\x00\x00\x00\x00\x00\x00\x1b\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01;E\x0f\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0f\x00\x00\x0020220910000000\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00;E\x0f\x00\x01\x01\x00\x00\x06\x05\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x03\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x01\x00\x00\x00\x01\x00\x00\x00', b'"\x01\x00\x00\xf43\x00\x00\x85\x00\x00\x00\x14\x00\x00\x00D898FD6DC80FD88F_##\x00\x00\x00\x00\x00\x14\x00\x00\x0062C20D284D202339_##\x00\x14\x00\x00\x00105E41477A829A72_##\x00\x01\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x0c\x00\x00\x00EVO5new.png\x00\x00\x00\x14\x00\x00\x0064A20BE482EC7A50_##\x00\x01\x0e\x01\x00\x00\x00\x00\x00\x00\x00\x00\x1b\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01;E\x0f\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0f\x00\x00\x0020220910000000\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00;E\x0f\x00\x01\x01\x00\x00\x06\x05\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x03\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x01\x00\x00\x00\x01\x00\x00\x00')
                with open(item.path, 'wb') as newfile: newfile.write(result)
image_folder = os.path.join(DevicePath, 'Tasks')
target_id = '16707'
found = any((target_id in name for name in os.listdir(image_folder)))
if found:
    sound_path = os.path.join(DevicePath, 'Databin', 'Client', 'Sound')
    with os.scandir(sound_path) as directory:
        for item in directory:
            if not item.name.startswith('.') and item.is_file():
                with open(item.path, 'rb') as file: result = file.read()
                result = result.replace(b'<A\x00', b'\x00\x00\x00')
                result = result.replace(b'1~\x19', b'<A\x00')
                result = result.replace(b'0~\x19', b'<A\x00')
                result = result.replace(b'/~\x19\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x00\x00\x00\x1d\x00\x00\x00Hero_WuKong_Skin_1670703_SFX', b'<A\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x00\x00\x00\x1d\x00\x00\x00Hero_WuKong_Skin_1670703_SFX')
                result = result.replace(b'<\x00\x00\x00\\\x8c\x02\x00\x14\x00\x00\x00Play_WuKong_VO_Move\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x04\x03\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00', b'')
                with open(item.path, 'wb') as newfile: newfile.write(result)
    actor_path = os.path.join(DevicePath, 'Databin', 'Client', 'Actor')
    with os.scandir(actor_path) as directory:
        for item in directory:
            if not item.name.startswith('.') and item.is_file():
                with open(item.path, 'rb') as file: result = file.read()
                result = result.replace(b'W\x03\x00\x00<A\x00\x00\xa7\x00\x00\x00\x14\x00\x00\x00EBC0C74462FF4B6A_##\x00\x07\x00\x00\x00\x14\x00\x00\x00DDB8BB646733B67E_##\x00\x07\x00\x00\x00301670\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x00\x00\x00\x00\x10\x00\x00\x00Share_16707.jpg\x00\x10\x00\x00\x00Share_16707.jpg\x00\x10\x00\x00\x00Share_16707.jpg\x00\n\x00\x00\x0016707.jpg\x00\x08\x00\x00\x00\x10\x00\x00\x00Skin_Icon_Model\x00\x14\x00\x00\x008407CA15068FFAAA_##\x00\x14\x00\x00\x00Skin_Icon_Animation\x00\x14\x00\x00\x00C35E60871AB1288B_##\x00\x15\x00\x00\x00Skin_Icon_Atmosphere\x00\x14\x00\x00\x007CD9214682BAB4D9_##\x00\x15\x00\x00\x00Skin_Icon_BackToTown\x00\x14\x00\x00\x0030F7AD035D47227A_##\x00\x10\x00\x00\x00Skin_Icon_Skill\x00\x14\x00\x00\x00B64FCE08AE9DDFE5_##\x00\x16\x00\x00\x00Skin_Icon_SoundEffect\x00\x14\x00\x00\x0051BF047372097407_##\x00\x13\x00\x00\x00Skin_Icon_Dialogue\x00\x14\x00\x00\x00E51142379BF893FC_##\x00\x14\x00\x00\x00Skin_Icon_HeadFrame\x00\x14\x00\x00\x00B68080AD661210A0_##\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00%\x00\x00\x00BG_Commons_01/BG_Commons_01_Platform\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x01/\t\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0b\x00\x00\x00301677.jpg\x00\x0f\x00\x00\x00301677head.jpg\x00\x01\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00', b'k\x03\x00\x00<A\x00\x00\xa7\x00\x00\x00\x14\x00\x00\x00EBC0C74462FF4B6A_##\x00\x07\x00\x00\x00\x14\x00\x00\x00DDB8BB646733B67E_##\x00\x07\x00\x00\x00301670\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x00\x00\x00\x00\x12\x00\x00\x00Share_16707_2.jpg\x00\x12\x00\x00\x00Share_16707_2.jpg\x00\x12\x00\x00\x00Share_16707_2.jpg\x00\x0c\x00\x00\x0016707_2.jpg\x00\x08\x00\x00\x00\x10\x00\x00\x00Skin_Icon_Model\x00\x14\x00\x00\x008407CA15068FFAAA_##\x00\x14\x00\x00\x00Skin_Icon_Animation\x00\x14\x00\x00\x00C35E60871AB1288B_##\x00\x15\x00\x00\x00Skin_Icon_Atmosphere\x00\x14\x00\x00\x007CD9214682BAB4D9_##\x00\x15\x00\x00\x00Skin_Icon_BackToTown\x00\x14\x00\x00\x0030F7AD035D47227A_##\x00\x10\x00\x00\x00Skin_Icon_Skill\x00\x14\x00\x00\x00B64FCE08AE9DDFE5_##\x00\x16\x00\x00\x00Skin_Icon_SoundEffect\x00\x14\x00\x00\x0051BF047372097407_##\x00\x13\x00\x00\x00Skin_Icon_Dialogue\x00\x14\x00\x00\x00E51142379BF893FC_##\x00\x14\x00\x00\x00Skin_Icon_HeadFrame\x00\x14\x00\x00\x00B68080AD661210A0_##\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00-\x00\x00\x00BG_wukongjuexing2/BG_wukongjuexing2_Platform\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x01/\t\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\r\x00\x00\x00301677_2.jpg\x00\x11\x00\x00\x00301677head_2.jpg\x00\x01\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00')
                result = result.replace(b'W\x03\x00\x00CA\x00\x00\xa7\x00\x00\x00\x14\x00\x00\x00EBC0C74462FF4B6A_##\x00\x00\x00\x00\x00\x14\x00\x00\x00DDB8BB646733B67E_##\x00\x07\x00\x00\x00301677\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x00\x00\x00\x00\x10\x00\x00\x00Share_16707.jpg\x00\x10\x00\x00\x00Share_16707.jpg\x00\x10\x00\x00\x00Share_16707.jpg\x00\n\x00\x00\x0016707.jpg\x00\x08\x00\x00\x00\x10\x00\x00\x00Skin_Icon_Model\x00\x14\x00\x00\x008407CA15068FFAAA_##\x00\x14\x00\x00\x00Skin_Icon_Animation\x00\x14\x00\x00\x00C35E60871AB1288B_##\x00\x15\x00\x00\x00Skin_Icon_Atmosphere\x00\x14\x00\x00\x007CD9214682BAB4D9_##\x00\x15\x00\x00\x00Skin_Icon_BackToTown\x00\x14\x00\x00\x0030F7AD035D47227A_##\x00\x10\x00\x00\x00Skin_Icon_Skill\x00\x14\x00\x00\x00B64FCE08AE9DDFE5_##\x00\x16\x00\x00\x00Skin_Icon_SoundEffect\x00\x14\x00\x00\x0051BF047372097407_##\x00\x13\x00\x00\x00Skin_Icon_Dialogue\x00\x14\x00\x00\x00E51142379BF893FC_##\x00\x14\x00\x00\x00Skin_Icon_HeadFrame\x00\x14\x00\x00\x00B68080AD661210A0_##\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00%\x00\x00\x00BG_Commons_01/BG_Commons_01_Platform\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x01/\t\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0b\x00\x00\x00301677.jpg\x00\x0f\x00\x00\x00301677head.jpg\x00\x01\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00', b'm\x03\x00\x00CA\x00\x00\xa7\x00\x00\x00\x14\x00\x00\x00EBC0C74462FF4B6A_##\x00\x00\x00\x00\x00\x14\x00\x00\x00DDB8BB646733B67E_##\x00\t\x00\x00\x00301677_2\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x00\x00\x00\x00\x12\x00\x00\x00Share_16707_2.jpg\x00\x12\x00\x00\x00Share_16707_2.jpg\x00\x12\x00\x00\x00Share_16707_2.jpg\x00\x0c\x00\x00\x0016707_2.jpg\x00\x08\x00\x00\x00\x10\x00\x00\x00Skin_Icon_Model\x00\x14\x00\x00\x008407CA15068FFAAA_##\x00\x14\x00\x00\x00Skin_Icon_Animation\x00\x14\x00\x00\x00C35E60871AB1288B_##\x00\x15\x00\x00\x00Skin_Icon_Atmosphere\x00\x14\x00\x00\x007CD9214682BAB4D9_##\x00\x15\x00\x00\x00Skin_Icon_BackToTown\x00\x14\x00\x00\x0030F7AD035D47227A_##\x00\x10\x00\x00\x00Skin_Icon_Skill\x00\x14\x00\x00\x00B64FCE08AE9DDFE5_##\x00\x16\x00\x00\x00Skin_Icon_SoundEffect\x00\x14\x00\x00\x0051BF047372097407_##\x00\x13\x00\x00\x00Skin_Icon_Dialogue\x00\x14\x00\x00\x00E51142379BF893FC_##\x00\x14\x00\x00\x00Skin_Icon_HeadFrame\x00\x14\x00\x00\x00B68080AD661210A0_##\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00-\x00\x00\x00BG_wukongjuexing2/BG_wukongjuexing2_Platform\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x01N\t\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\r\x00\x00\x00301677_2.jpg\x00\x11\x00\x00\x00301677_2head.jpg\x00\x01\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00')
                with open(item.path, 'wb') as newfile: newfile.write(result)
    shop_path = os.path.join(DevicePath, 'Databin', 'Client', 'Shop')
    with os.scandir(shop_path) as directory:
        for item in directory:
            if not item.name.startswith('.') and item.is_file():
                with open(item.path, 'rb') as file: result = file.read()
                result = result.replace(b'"\x01\x00\x00<A\x00\x00\xa7\x00\x00\x00\x14\x00\x00\x000B0B75B334002849_##\x00\x00\x00\x00\x00\x14\x00\x00\x006B7679BBD5264133_##\x00\x14\x00\x00\x00942E74C2AD28AE4C_##\x00\x01\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x0c\x00\x00\x00EVO1new.png\x00\x01\x00\x14\x00\x00\x00F838F00FE58B6359_##\x00\x01\x0e\x01\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01KC\x0f\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0f\x00\x00\x0020210323000000\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00KC\x0f\x00\x01\x01\x00\x00\x06\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x06\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x01\x00\x00\x00\x00\x00\x00\x00', b'"\x01\x00\x00<A\x00\x00\xa7\x00\x00\x00\x14\x00\x00\x000B0B75B334002849_##\x00\x00\x00\x00\x00\x14\x00\x00\x006B7679BBD5264133_##\x00\x14\x00\x00\x00942E74C2AD28AE4C_##\x00\x01\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x0c\x00\x00\x00EVO5new.png\x00\x01\x00\x14\x00\x00\x00F838F00FE58B6359_##\x00\x01\x0e\x01\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01KC\x0f\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0f\x00\x00\x0020210323000000\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00KC\x0f\x00\x01\x01\x00\x00\x06\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x06\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x01\x00\x00\x00\x00\x00\x00\x00')
                with open(item.path, 'wb') as newfile: newfile.write(result)
image_folder = os.path.join(DevicePath, 'Tasks')
target_id = '52011'
found = any((target_id in name for name in os.listdir(image_folder)))
if found:
    sound_path = os.path.join(DevicePath, 'Databin', 'Client', 'Motion')
    with os.scandir(sound_path) as directory:
        for item in directory:
            if not item.name.startswith('.') and item.is_file():
                with open(item.path, 'rb') as file: result = file.read()
                result = result.replace(b' \xcb\x00\x00\x99\x01', b' \xcb\x00\x00\x9b\x01')
                with open(item.path, 'wb') as newfile: newfile.write(result)
image_folder = 'Tasks'
source_folder = 'Prefab_Characters'
target_prefixes = []
for f in os.listdir(image_folder):
    if f.endswith('.jpg'):
        hero_id = os.path.splitext(f)[0]
        prefix = hero_id[:3]
        target_prefixes.append(prefix)
print
for filename in os.listdir(source_folder):
    if filename.startswith('Actor_') and '_Infos.pkg.bytes' in filename:
        hero_num = filename.split('_')[1]
        if hero_num[:3] in target_prefixes:
            file_path = os.path.join(source_folder, filename)
            try:
                with zipfile.ZipFile(file_path, 'r') as zip_ref:
                    zip_ref.extractall(source_folder)
                    print
            except zipfile.BadZipFile: print

def process_hero_files(hero_path: str) -> None:
    if not os.path.exists(hero_path):
        print
        return
    for hero_name in os.listdir(hero_path):
        hero_dir = os.path.join(hero_path, hero_name)
        if not os.path.isdir(hero_dir): continue
        print
        for _cur, filename in [(_d, _f) for _d, _s, _fs in os.walk(hero_dir) for _f in sorted(_fs)]:
            if filename.endswith('.bytes'):
                new_name = os.path.splitext(filename)[0] + '.xml'
                old_path = os.path.join(_cur, filename)
                new_path = os.path.join(_cur, new_name)
                if os.path.exists(new_path):
                    print
                    continue
                with open(old_path, 'rb') as fh: raw = fh.read()
                data, prefix = (raw, None)
                if not (k_readable_text(raw) or k_binary_tree_ok(raw)):
                    k_zdict_refresh()
                    pos = raw.find(K_ZMAGIC, 0, 32)
                    dec = k_decompress(raw)
                    if dec is not None: data, prefix = (dec, raw[:pos])
                try:
                    if not k_readable_text(data): data = bytes_to_xml(data)
                    with open(new_path, 'wb') as fh: fh.write(data)
                    os.remove(old_path)
                    _INFO_XML.add(os.path.normpath(new_path))
                    if prefix is not None: _Z_INFO[os.path.normpath(old_path)] = prefix
                except Exception as e:
                    if os.path.exists(new_path): os.remove(new_path)
                    ui.warn(f'แปลง bytes→xml ไม่ได้ ({e})', old_path)
databin_prepare()
if __name__ == '__main__':
    process_hero_files('Prefab_Characters/Prefab_Hero')
    process_hero_files('Prefab_Characters/Prefab_Pet')
folder_path = './Prefab_Characters'
protected_folders = ['Prefab_Hero', 'Prefab_Pet']
if os.path.exists(folder_path) and os.path.isdir(folder_path):
    for name in os.listdir(folder_path):
        path = os.path.join(folder_path, name)
        if name in protected_folders: continue
        if os.path.isfile(path): os.remove(path)
        elif os.path.isdir(path): shutil.rmtree(path)
image_folder = 'Tasks'
allowed_images = ['11620', '11120', '54805', '13314', '13213', '12912', '52710', '19016', '19908', '13213']

def replace_items(source_parent, target_parent, source_tag, target_tag):
    source = source_parent.find(source_tag)
    target = target_parent.find(target_tag)
    if source is None or target is None: return
    new_items = [item.text for item in source.findall('Item') if item.text and item.text.strip()]
    for item in list(target): target.remove(item)
    for val in new_items: ET.SubElement(target, 'Item', Var='String', Type='System.String').text = val

def replace_camera(source_parent, target_parent, source_tag, target_tag):
    source = source_parent.find(source_tag)
    target = target_parent.find(target_tag)
    if source is not None and target is not None and source.text: target.text = source.text

def replace_node_by_tag_after(source_parent, target_parent, source_tag, after_tag):
    source_node = source_parent.find(source_tag)
    if source_node is None: return
    children = list(target_parent)
    for i, child in enumerate(children):
        if child.tag == after_tag:
            for j in range(i + 1, len(children)):
                if children[j].tag == source_tag:
                    children[j].text = source_node.text
                    return

def copy_node_before(root, skin_item, node_name, before_node_name):
    source_node = skin_item.find(node_name)
    if source_node is None: return
    for existing in root.findall(node_name): root.remove(existing)
    target_parent = root
    before_node = root.find(before_node_name)
    if before_node is None: return
    new_node = ET.Element(source_node.tag, source_node.attrib)
    new_node.text = source_node.text
    index = list(target_parent).index(before_node)
    target_parent.insert(index, new_node)

def indent(elem, level=0):
    i = '\n' + level * '   '
    if len(elem):
        if not elem.text or not elem.text.strip(): elem.text = i + '   '
        for child in elem: indent(child, level + 1)
        if not elem.tail or not elem.tail.strip(): child.tail = i
    if level and (not elem.tail or not elem.tail.strip()): elem.tail = i

def update_lobby_show(root, show_path, camera_path):
    showLOD_node = root.find('.//ArtSkinLobbyShowLOD')
    if showLOD_node is not None:
        for item in list(showLOD_node): showLOD_node.remove(item)
        ET.SubElement(showLOD_node, 'Item', Var='String', Type='System.String').text = show_path
    idleLOD_node = root.find('.//ArtSkinLobbyIdleShowLOD')
    if idleLOD_node is not None:
        for item in list(idleLOD_node): idleLOD_node.remove(item)
        for _ in range(3): ET.SubElement(idleLOD_node, 'Item', Var='String', Type='System.String').text = ' '
    camera_node = root.find('.//ArtSkinLobbyShowCamera')
    if camera_node is not None: camera_node.text = camera_path

def remove_light_nodes_near_run_speed(root):
    for run_speed in root.findall('.//runAnimationBaseSpeed'):
        parent = None
        for p in root.iter():
            if run_speed in list(p):
                parent = p
                break
        if parent is None: continue
        for tag in ['bUnityLight']:
            node = parent.find(tag)
            if node is not None: parent.remove(node)

def auto_copy_string_nodes_before_skinprefab(root, skin_item):
    skinprefab = root.find('.//SkinPrefab')
    if skinprefab is None: return
    parent = root
    insert_index = list(parent).index(skinprefab)
    has_ori = root.find('.//oriSkinUseNewMecanim') is not None
    for node in list(skin_item):
        if node.attrib.get('Var') != 'String': continue
        if not node.text or not node.text.strip(): continue
        if has_ori and node.tag == 'useNewMecanim': continue
        for exist in root.findall(node.tag): parent.remove(exist)
        new_node = ET.Element(node.tag, node.attrib)
        new_node.text = node.text
        parent.insert(insert_index, new_node)
        insert_index += 1

def convert_skin_id(img):
    if len(img) >= 2 and img[-2:] == '01': skin_id = str(int(img[:-2] + img[-1]) + 1)
    else: skin_id = str(int(img) + 1)
    return skin_id
filenames = [f for f in os.listdir(image_folder) if f.lower().endswith(('.jpg', '.png', '.jpeg'))]
image_bases = [os.path.splitext(f)[0] for f in filenames]
for base_id, config in SPECIAL_AW_SKINS.items():
    has_image = any((name.startswith(base_id) for name in image_bases))
    if not has_image: continue
    options = list(config.keys())
    if base_id not in _SKIN_CHOICES: k_ask_special(base_id)
    choice = _SKIN_CHOICES.get(base_id, '')
    if choice.isdigit() and 1 <= int(choice) <= len(options):
        selected_name = options[int(choice) - 1]
        selected_aw_paths[base_id] = config[selected_name]
        ui.info(f'AW เลือก: {selected_name}')
    else:
        selected_aw_paths[base_id] = None
        ui.info('AW: ข้าม (ใช้ค่าเริ่มต้น)')
if not filenames:
    ui.error('ไม่พบรูปสกินในโฟลเดอร์', image_folder)
    exit()
HOK_TAGS_TO_REMOVE_HERO_DIR = '116'
HOK_TAGS_TO_REMOVE = ('isHokSkin', 'hasHokCameraAnim', 'useStateDrivenMecanim')

def remove_hok_tags(root):
    removed = 0
    for parent in list(root.iter()):
        for child in list(parent):
            if child.tag in HOK_TAGS_TO_REMOVE:
                parent.remove(child)
                removed += 1
    return removed

def remove_tags(root, tags):
    for parent in list(root.iter()):
        for child in list(parent):
            if child.tag in tags: parent.remove(child)
success_files = []
failed_files = []
for filename in filenames:
    base = os.path.splitext(filename)[0]
    hero_code = base[:3]
    skin_raw = base[3:]
    skin_num = int(skin_raw.lstrip('0')) + 1
    skin_id = f'{hero_code}{skin_num}'
    matched_hero = None
    for hero in heroes:
        if hero.startswith(hero_code):
            matched_hero = hero
            break
    if matched_hero is None:
        failed_files.append(filename)
        continue
    hero_folder = os.path.join('Prefab_Characters', 'Prefab_Hero', matched_hero)
    pet_folder = os.path.join('Prefab_Characters', 'Prefab_Pet', f'{matched_hero}_Pet')
    normal_xml_file = os.path.join(hero_folder, f'{matched_hero}_actorinfo.xml')
    trap_xml_file = os.path.join(hero_folder, f'{matched_hero}_trap_actorinfo.xml')
    pet_xml_file = os.path.join(pet_folder, f'{matched_hero}_Pet_actorinfo.xml')
    xml_filenames = glob.glob(os.path.join(hero_folder, '*_actorinfo.xml'))
    xml_filenames += glob.glob(os.path.join(pet_folder, '*_actorinfo.xml'))
    if not xml_filenames: xml_filenames = [normal_xml_file, trap_xml_file, pet_xml_file]
    for xml_file in xml_filenames:
        if not os.path.exists(xml_file):
            failed_files.append(xml_file)
            continue
        print
        with open(xml_file, 'r', encoding='utf-8') as f: xml_text = f.read()
        pattern = '(<useNewMecanim Var="String" Type="System.Boolean">True</useNewMecanim>)'
        replacement = '<oriSkinUseNewMecanim Var="String" Type="System.Boolean">True</oriSkinUseNewMecanim>\\n\\1'
        if '<oriSkinUseNewMecanim' not in xml_text: xml_text = re.sub(pattern, replacement, xml_text)
        pattern2 = '(Prefab_Characters/Prefab_Hero/133_DiRenJie/13312_DiRenJie_AW1)'
        replacement2 = 'Prefab_Characters/Prefab_Hero/133_DiRenJie/Awaken/13312_DiRenJie_04'
        xml_text = re.sub(pattern2, replacement2, xml_text)
        pattern3 = '(<Item Var="String" Type="System.String">Prefab_Characters/Prefab_Hero/116_JingKe/11621_JingKe_AW1)'
        if base == '11620' and selected_aw_paths.get('11620'): replacement3 = selected_aw_paths['11620']
        else: replacement3 = '<Item Var="String" Type="System.String">Prefab_Characters/Prefab_Hero/116_JingKe/11621_JingKe_AW5'
        xml_text = re.sub(pattern3, replacement3, xml_text)
        pattern12 = '(<Item Var="String" Type="System.String">Prefab_Characters/Prefab_Hero/520_Veres/5208_Veres)'
        if base == '52007' and selected_aw_paths.get('52007'): replacement12 = selected_aw_paths['52007']
        else: replacement12 = '<Item Var="String" Type="System.String">Prefab_Characters/Prefab_Hero/520_Veres/5208_Veres'
        xml_text = re.sub(pattern12, replacement12, xml_text)
        pattern4 = '(Prefab_Characters/Prefab_Hero/167_WuKong/1678_SunWuKong_AW1)'
        replacement4 = 'Prefab_Characters/Prefab_Hero/167_WuKong/Awaken/1678_SunWuKong_03'
        xml_text = re.sub(pattern4, replacement4, xml_text)
        pattern5 = '(<ArtSkinLobbyShowCamera Var="String" Type="System.String">Prefab_Characters/Prefab_Hero/116_JingKe/Awaken/11621_JingKe_AW1_Cam</ArtSkinLobbyShowCamera>)'
        replacement5 = '<ArtSkinLobbyShowMovie Var="String" Type="System.String">Prefab_Characters/Prefab_Hero/116_JingKe/Awaken/11621_Jingke_Movie</ArtSkinLobbyShowMovie>\\n\\1'
        xml_text = re.sub(pattern5, replacement5, xml_text)
        pattern6 = '(<ArtSkinLobbyShowCamera Var="String" Type="System.String">Prefab_Characters/Prefab_Hero/167_WuKong/Awaken/1678_SunWuKong_03_Cam</ArtSkinLobbyShowCamera>)'
        replacement6 = '<ArtSkinLobbyShowMovie Var="String" Type="System.String">Prefab_Characters/Prefab_Hero/167_WuKong/Awaken/1678_SunWuKong_03_Movie</ArtSkinLobbyShowMovie>\\n\\1'
        xml_text = re.sub(pattern6, replacement6, xml_text)
        exclude_skins = ['13316', '14120', '15905']
        if skin_id not in exclude_skins:
            pattern7 = '\\s*<bDisableCameraOnLoaded[^>]*>True</bDisableCameraOnLoaded>'
            xml_text = re.sub(pattern7, '', xml_text)
        pattern8 = '(<CrossFadeTime Var="String" Type="System.Single">0</CrossFadeTime>)'
        replacement8 = ''
        xml_text = re.sub(pattern8, replacement8, xml_text)
        pattern9 = '(<useTimeline Var="String" Type="System.Boolean">True</useTimeline>)'
        replacement9 = ''
        xml_text = re.sub(pattern9, replacement9, xml_text)
        exclude_skins = {'15905'}
        if skin_id not in exclude_skins:
            pattern11 = '</IdleShowConfigs>\\s*<bDisableCameraOnLoaded Var="String" Type="System.Boolean">True</bDisableCameraOnLoaded>'
            replacement11 = '</IdleShowConfigs>'
            xml_text = re.sub(pattern11, replacement11, xml_text)
        pattern13 = '(<Item Var="String" Type="System.String">Prefab_Characters/Prefab_Hero/545_Aim/5455_Aim)'
        if base == '54504' and selected_aw_paths.get('54504'): replacement13 = selected_aw_paths['54504']
        else: replacement13 = '<Item Var="String" Type="System.String">Prefab_Characters/Prefab_Hero/545_Aim/5455_Aim'
        xml_text = re.sub(pattern13, replacement13, xml_text)
        root = ET.fromstring(xml_text)
        tree = ET.ElementTree(root)
        skin_item = None
        search_id = base if '_trap_' in xml_file else skin_id
        for item in root.findall(".//Item[@Var='Com'][@Type='Assets.Scripts.GameLogic.SkinElement']"):
            for child in item.iter():
                if child.text and search_id in child.text:
                    skin_item = item
                    break
            if skin_item is not None: break
        if skin_item is not None:
            pairs = [('ArtSkinPrefabLOD', 'ArtPrefabLOD'), ('ArtSkinLobbyShowLOD', 'ArtLobbyShowLOD'), ('ArtSkinLobbyIdleShowLOD', 'ArtLobbyIdleShowLOD')]
            for source_tag, target_tag in pairs:
                replace_items(skin_item, root, source_tag, target_tag)
                target = root.find(f'.//{target_tag}')
                if target is not None:
                    for item in target.findall('Item'):
                        value = item.text or ''
                        if target_tag == 'ArtPrefabLOD':
                            for i in range(2, 10): value = value.replace(f'_LOD{i}', '_LOD1')
                        elif target_tag == 'ArtLobbyIdleShowLOD':
                            for i in range(2, 10): value = value.replace(f'_IdleShow{i}', '_IdleShow1')
                        item.text = value
            if base == '13311': update_lobby_show(skin_item, 'Prefab_Characters/Prefab_Hero/133_DiRenJie/1331_DiRenJie_Cam', 'Prefab_Characters/Prefab_Hero/133_DiRenJie/Awaken/13312_DiRenJie_AW5_Cam')
            elif base == '11620': update_lobby_show(skin_item, 'Prefab_Characters/Prefab_Hero/116_JingKe/Awaken/11621_JingKe_AW1_Cam', 'Prefab_Characters/Prefab_Hero/116_JingKe/Awaken/11621_JingKe_AW5_Cam')
            elif base == '16707': update_lobby_show(skin_item, 'Prefab_Characters/Prefab_Hero/167_WuKong/1678_SunWuKong_AW1_Cam', 'Prefab_Characters/Prefab_Hero/167_WuKong/Awaken/1678_SunWuKong_03_Cam')
            elif hero_code == '190' and base in ('19015', '19016'): remove_tags(root, ('useMecanim',))
            elif hero_code == '548' and base in ('54805',): remove_tags(root, ('useMecanim',))
            elif hero_code == '542' and base in ('54211',): remove_tags(root, ('useMecanim', 'oriSkinUseNewMecanim', 'useNewMecanim'))
            print
            success_files.append(xml_file)
        if skin_item is not None: auto_copy_string_nodes_before_skinprefab(root, skin_item)
        remove_light_nodes_near_run_speed(root)
        if hero_code == HOK_TAGS_TO_REMOVE_HERO_DIR: remove_hok_tags(root)
        indent(root)
        tree.write(xml_file, encoding='utf-8')
for xml_file in success_files:
    tree = ET.parse(xml_file)
    root = tree.getroot()
    image_names = [os.path.splitext(f)[0] for f in os.listdir(image_folder) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
    found_images = [name for name in image_names if name in allowed_images]
    for img in found_images:
        skin_id = convert_skin_id(img)
        template = None
        for item in root.findall(".//Item[@Type='Assets.Scripts.GameLogic.SkinElement']"):
            block_text = ''.join(ET.tostring(item, encoding='unicode'))
            if f'/{skin_id}_' in block_text:
                template = item
                print
                break
        if template is not None:
            for item in root.findall(".//Item[@Type='Assets.Scripts.GameLogic.SkinElement']"):
                if item is not template:
                    item.clear()
                    for child in template: item.append(child)
            print
    out_file = f'{xml_file.replace('.xml', '')}.xml'
    tree.write(out_file, encoding='utf-8', xml_declaration=True)
    print
print
for f in success_files: print
print
for f in failed_files: print
for main_path in ['Prefab_Characters/Prefab_Hero', 'Prefab_Characters/Prefab_Pet']:
    if os.path.exists(main_path):
        for matched_hero in os.listdir(main_path):
            char_prefab_path = os.path.join(main_path, matched_hero)
            if not os.path.isdir(char_prefab_path): continue
            for _cur, filename in [(_d, _f) for _d, _s, _fs in os.walk(char_prefab_path) for _f in sorted(_fs)]:
                if filename.endswith('.xml'):
                    old_filepath = os.path.join(_cur, filename)
                    if os.path.normpath(_cur) != os.path.normpath(char_prefab_path) and os.path.normpath(old_filepath) not in _INFO_XML: continue
                    new_filename = os.path.splitext(filename)[0] + '.bytes'
                    new_filepath = os.path.join(_cur, new_filename)
                    tree = ET.parse(old_filepath).getroot()
                    k_add_credit_if_actor(tree)
                    out_data = xml_to_bytes(tree)
                    _pfx = _Z_INFO.pop(os.path.normpath(new_filepath), None)
                    if _pfx is not None:
                        k_zdict_refresh()
                        out_data = k_pack_like(out_data, _pfx)
                    with open(new_filepath, 'wb') as f: f.write(out_data)
                    os.remove(old_filepath)
ui.stage('สร้าง Actor_xxx_Infos')
base_path = 'Prefab_Characters'
hero_base = os.path.join(base_path, 'Prefab_Hero')
pet_base = os.path.join(base_path, 'Prefab_Pet')
hero_folders = {}
if os.path.exists(hero_base):
    for folder in os.listdir(hero_base):
        folder_path = os.path.join(hero_base, folder)
        if os.path.isdir(folder_path):
            match = re.match('(\\d+)', folder)
            if match:
                prefix = match.group(1)
                hero_folders[prefix] = folder_path
for prefix, hero_path in hero_folders.items():
    zip_name = os.path.join(base_path, f'Actor_{prefix}_Infos.pkg.bytes')
    with zipfile.ZipFile(zip_name, 'w', compression=zipfile.ZIP_STORED) as zipf:
        for root, dirs, files in os.walk(hero_path):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, os.path.dirname(hero_base))
                zipf.write(file_path, arcname)
        if os.path.exists(pet_base):
            for pet_folder in os.listdir(pet_base):
                pet_match = re.match('(\\d+)', pet_folder)
                if pet_match and pet_match.group(1) == prefix:
                    pet_path = os.path.join(pet_base, pet_folder)
                    for root, dirs, files in os.walk(pet_path):
                        for file in files:
                            file_path = os.path.join(root, file)
                            arcname = os.path.relpath(file_path, os.path.dirname(hero_base))
                            zipf.write(file_path, arcname)
for item in os.listdir(base_path):
    item_path = os.path.join(base_path, item)
    if os.path.isdir(item_path): shutil.rmtree(item_path)
print
image_folder = 'Tasks'
target_prefix = '116'
found = False
for file in os.listdir(image_folder):
    name_only = os.path.splitext(file)[0]
    if name_only.startswith(target_prefix):
        found = True
        break
if found:
    print
    folder_path = os.path.join('Databin', 'Client', 'Character')
    os.makedirs(folder_path, exist_ok=True)
    file_path = os.path.join(folder_path, 'ResCharacterComponent.bytes')
    message = 'เจ้าของจัดทำด้วย '
    with open(file_path, 'w', encoding='utf-8') as f: f.write(message)
    _DB_Z.pop(os.path.normpath(file_path), None)
    print
else: print
HERE = Path(__file__).resolve().parent

def find_file(name):
    for d in (HERE / 'Thanos', HERE / 'Databin' / 'Client' / 'Huanhua', HERE / 'Databin' / 'Client', HERE / 'Databin', HERE):
        p = d / f'{name}.bytes'
        if p.exists(): return p
    return None
FULL_AXIS_HEROES = {123, 152, 166, 520, 524, 543, 545, 595, 596, 598}
SKIN_BUTTON = {54309: 60, 10916: 61, 12107: 62, 50613: 63, 15217: 64, 14120: 65, 15905: 67, 13316: 68, 10618: 69, 53612: 70, 17108: 71, 15016: 72, 52810: 73, 13707: 74, 19016: 75, 13215: 76, 14215: 77, 59602: 78, 59703: 79, 59903: 80, 10812: 81, 10917: 82, 54807: 83, 19111: 84, 12313: 85, 59804: 86, 54211: 87, 13615: 88, 11122: 89, 52016: 90, 54508: 91, 52417: 92, 59501: 93, 15018: 95, 14111: 1, 15212: 2, 19906: 3, 11115: 4, 11812: 5, 11614: 6, 11616: 7, 15711: 8, 19508: 9, 15012: 10, 13116: 11, 13015: 12, 15412: 13, 52011: 14, 15013: 15, 54307: 16, 15015: 17, 10620: 19, 13118: 20, 51015: 21, 59702: 22, 19015: 23, 13613: 24, 13314: 25, 11107: 26, 52414: 27, 59901: 28, 59802: 29, 10915: 30, 15413: 31, 50119: 32, 11620: 33, 11120: 34, 13706: 35, 10714: 36, 52113: 37, 50120: 38, 54805: 39, 19109: 40, 17408: 42, 12913: 43, 50108: 44, 11215: 45, 13213: 46, 15903: 47, 54507: 48, 52415: 49, 52908: 50, 15009: 52, 19908: 53, 53806: 54, 52809: 55, 59902: 56, 16612: 58, 14214: 59, 10622: 96, 11123: 97, 59301: 98}
SKIN_BILL = {12910: 1, 13210: 2, 16710: 3, 15212: 4, 11812: 5, 19906: 6, 11616: 7, 15012: 9, 15711: 10, 19508: 8, 15412: 11, 13015: 12, 13116: 13, 17517: 14, 52011: 15, 15013: 16, 54307: 17, 15014: 18, 10620: 19, 15015: 20, 13118: 21, 10914: 22, 51015: 23, 59702: 24, 19015: 25, 13613: 26, 13314: 27, 11107: 28, 53708: 30, 52414: 29, 50119: 31, 11620: 32, 11120: 33, 13706: 34, 11215: 35, 13213: 36, 15306: 37, 50108: 38, 17408: 42, 52415: 43, 54805: 44, 15009: 45, 19614: 46, 19908: 47, 54507: 48, 14111: 49, 53806: 50, 52809: 51, 54309: 52, 16612: 53, 14214: 54, 10916: 55, 12107: 56, 13119: 57, 15217: 58, 19016: 59, 53612: 60, 15016: 61, 17108: 62, 12312: 63, 13215: 64, 12313: 65, 59903: 66, 10812: 67, 52417: 68, 59804: 70, 54211: 71, 11123: 72}
IMG_DIR_NAMES = ('.Tasks', 'Tasks')
IMG_EXTS = {'.jpg', '.jpeg', '.png', '.webp'}
HS_MAGIC = bytes.fromhex('224a6700')
HS_BASE_KEY = bytes.fromhex('9964b1b06b038d7fb77db6a754908b73')
HS_IFIX = struct.pack('<Q', 2293562864728595408)
HS_MODES = ('cbc', 'ecb', 'ctr', 'cfb', 'ofb')

def hs_derive_key(name):
    h = 0
    for ch in name:
        c = ord(ch)
        if 97 <= c <= 122: c -= 32
        h = h * 31 + c & 4294967295
    return bytes((b ^ h >> (i & 3) * 8 & 255 for i, b in enumerate(HS_BASE_KEY)))

def _hs_tables():
    sbox = [0] * 256
    p = q = 1
    while True:
        p = p ^ p << 1 & 255 ^ (27 if p & 128 else 0)
        q ^= q << 1
        q ^= q << 2
        q ^= q << 4
        q &= 255
        if q & 128: q ^= 9
        x = q ^ (q << 1 | q >> 7) & 255 ^ (q << 2 | q >> 6) & 255 ^ (q << 3 | q >> 5) & 255 ^ (q << 4 | q >> 4) & 255
        sbox[p] = (x ^ 99) & 255
        if p == 1: break
    sbox[0] = 99
    inv = [0] * 256
    for i, v in enumerate(sbox): inv[v] = i
    return (sbox, inv)
HS_SBOX, HS_INV = _hs_tables()
def _hs_xt(a): return (a << 1 ^ 27) & 255 if a & 128 else a << 1

def _hs_mul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        a = _hs_xt(a)
        b >>= 1
    return r
HS_MUL = {n: [_hs_mul(i, n) for i in range(256)] for n in (2, 3, 9, 11, 13, 14)}

class HsAES:
    def __init__(self, key):
        nk = len(key) // 4
        self.nr = nk + 6
        w = [list(key[4 * i:4 * i + 4]) for i in range(nk)]
        rcon = 1
        for i in range(nk, 4 * (self.nr + 1)):
            t = w[i - 1][:]
            if i % nk == 0:
                t = t[1:] + t[:1]
                t = [HS_SBOX[b] for b in t]
                t[0] ^= rcon
                rcon = _hs_xt(rcon)
            elif nk > 6 and i % nk == 4: t = [HS_SBOX[b] for b in t]
            w.append([a ^ b for a, b in zip(w[i - nk], t)])
        self.rk = [sum(w[4 * r:4 * r + 4], []) for r in range(self.nr + 1)]
    def enc(self, blk):
        M = HS_MUL
        s = [a ^ b for a, b in zip(blk, self.rk[0])]
        for r in range(1, self.nr + 1):
            s = [HS_SBOX[b] for b in s]
            s = [s[(i + 4 * (i % 4)) % 16] for i in range(16)]
            if r != self.nr:
                n = []
                for c in range(0, 16, 4):
                    a0, a1, a2, a3 = s[c:c + 4]
                    n += [M[2][a0] ^ M[3][a1] ^ a2 ^ a3, a0 ^ M[2][a1] ^ M[3][a2] ^ a3, a0 ^ a1 ^ M[2][a2] ^ M[3][a3], M[3][a0] ^ a1 ^ a2 ^ M[2][a3]]
                s = n
            s = [a ^ b for a, b in zip(s, self.rk[r])]
        return bytes(s)
    def dec(self, blk):
        M = HS_MUL
        s = [a ^ b for a, b in zip(blk, self.rk[self.nr])]
        for r in range(self.nr - 1, -1, -1):
            s = [s[(i - 4 * (i % 4)) % 16] for i in range(16)]
            s = [HS_INV[b] for b in s]
            s = [a ^ b for a, b in zip(s, self.rk[r])]
            if r != 0:
                n = []
                for c in range(0, 16, 4):
                    a0, a1, a2, a3 = s[c:c + 4]
                    n += [M[14][a0] ^ M[11][a1] ^ M[13][a2] ^ M[9][a3], M[9][a0] ^ M[14][a1] ^ M[11][a2] ^ M[13][a3], M[13][a0] ^ M[9][a1] ^ M[14][a2] ^ M[11][a3], M[11][a0] ^ M[13][a1] ^ M[9][a2] ^ M[14][a3]]
                s = n
        return bytes(s)
def _hs_xor(a, b): return bytes((x ^ y for x, y in zip(a, b)))

def _hs_decrypt(body, key, mode):
    a = HsAES(key)
    blocks = [body[i:i + 16] for i in range(0, len(body), 16)]
    iv = bytes(16)
    out = []
    if mode == 'ecb': out = [a.dec(b) for b in blocks]
    elif mode == 'cbc':
        prev = iv
        for b in blocks:
            out.append(_hs_xor(a.dec(b), prev))
            prev = b
    elif mode == 'ctr':
        ctr = int.from_bytes(iv, 'big')
        for b in blocks:
            out.append(_hs_xor(b, a.enc(ctr.to_bytes(16, 'big'))))
            ctr = (ctr + 1) % (1 << 128)
    elif mode == 'cfb':
        prev = iv
        for b in blocks:
            out.append(_hs_xor(b, a.enc(prev)))
            prev = b
    else:
        prev = iv
        for b in blocks:
            prev = a.enc(prev)
            out.append(_hs_xor(b, prev))
    return b''.join(out)

def _hs_encrypt_cbc(plain, key):
    pad = 16 - len(plain) % 16
    data = plain + bytes([pad]) * pad
    a = HsAES(key)
    prev, out = (bytes(16), [])
    for i in range(0, len(data), 16):
        prev = a.enc(_hs_xor(data[i:i + 16], prev))
        out.append(prev)
    return b''.join(out)

def _hs_entropy(b):
    if not b: return 8.0
    c = _hs_Counter(b)
    return -sum((v / len(b) * _hs_math.log2(v / len(b)) for v in c.values()))

def _hs_valid(plain):
    head = plain[:256]
    magics = (HS_IFIX, b'x\x01', b'x\x9c', b'x\xda', b'\x1f\x8b', b'PK\x03\x04')
    if any((head.startswith(m) for m in magics)) or _hs_entropy(head) < 6.0: return True
    return sum((32 <= x < 127 or x in (9, 10, 13) for x in head)) / max(len(head), 1) > 0.85

def _hs_keys():
    kf = HERE / 'keys.txt'
    raw = []
    if kf.exists():
        for line in kf.read_text(encoding='utf-8').splitlines():
            line = line.strip()
            if not line: continue
            try:
                h = _hs_bin.unhexlify(line)
                if len(h) in (16, 24, 32): raw.append(h)
            except Exception: pass
            raw.append(line.encode('utf-8'))
    keys = []
    for k in raw:
        if len(k) in (16, 24, 32): keys.append(k)
        elif len(k) < 32:
            n = 16 if len(k) < 16 else 24 if len(k) < 24 else 32
            keys.append(k.ljust(n, b'\x00'))
    return keys

def hs_decode(path):
    data = Path(path).read_bytes()
    if data[:4] != HS_MAGIC or len(data) < 24 or (len(data) - 8) % 16: raise ValueError('รูปแบบไฟล์ไม่ตรง (ไม่ใช่ไฟล์เข้ารหัส 224a6700)')
    size = struct.unpack_from('<I', data, 4)[0]
    body = data[8:]
    pad = len(body) - size
    base = os.path.basename(str(path))
    keys = list(dict.fromkeys([hs_derive_key(os.path.splitext(base)[0]), hs_derive_key(base)] + _hs_keys()))
    for key, mode in _hs_it.product(keys, HS_MODES):
        if not 1 <= pad <= 16: break
        if mode in ('cbc', 'ecb'):
            a = HsAES(key)
            if mode == 'cbc':
                prev = body[-32:-16] if len(body) >= 32 else bytes(16)
                tail = _hs_xor(a.dec(body[-16:]), prev)
            else: tail = a.dec(body[-16:])
            if tail[16 - pad:] != bytes([pad]) * pad: continue
        full = _hs_decrypt(body, key, mode)
        if full[size:] != bytes([pad]) * pad: continue
        plain = full[:size]
        if not _hs_valid(plain): continue
        for how, fn in (('zlib', _hs_zlib.decompress), ('gzip', _hs_gzip.decompress)):
            try: return {'plain': fn(plain), 'how': how, 'key': key, 'mode': mode, 'zhead': plain[:2] if how == 'zlib' else None}
            except Exception: pass
        return {'plain': plain, 'how': 'raw', 'key': key, 'mode': mode, 'zhead': None}
    raise ValueError('ถอดรหัสไม่สำเร็จ - คีย์/โหมดไม่ตรง (ชื่อไฟล์ต้องเป็น HeroSkin_N.bytes ตามเดิม)')

def hs_encode(plain, meta):
    payload = plain
    if meta['how'] == 'zlib':
        level = {1: 1, 94: 4, 156: 6, 218: 9}.get(meta['zhead'][1], 9)
        payload = _hs_zlib.compress(plain, level)
    elif meta['how'] == 'gzip': payload = _hs_gzip.compress(plain, 9, mtime=0)
    if meta['mode'] != 'cbc': raise ValueError('ไฟล์ต้นฉบับใช้โหมด %s - เข้ารหัสกลับรองรับเฉพาะ CBC' % meta['mode'])
    return HS_MAGIC + struct.pack('<I', len(payload)) + _hs_encrypt_cbc(payload, meta['key'])
TH_MAGIC_INT = 2293562864728595408
_TH_TYPE_RE = _th_re.compile(', [^,\\[\\]]+, Version=[^,]+, Culture=[^,]+, PublicKeyToken=[^,\\[\\]]+')
_TH_BAD_XML = _th_re.compile('[\x00-\x08\x0b\x0c\r\x0e-\x1f\ufffe\uffff]')
T_PERSONAL_BTN = 'Assets.Scripts.GameSystem.PersonalButton'
T_PLAYERBASE = 'LDataProvider.PlayerBase'
T_LIST_UINT_FULL = 'System.Collections.Generic.List`1[[System.UInt32, mscorlib, Version=4.0.0.0, Culture=neutral, PublicKeyToken=b77a5c561934e089]], mscorlib, Version=4.0.0.0, Culture=neutral, PublicKeyToken=b77a5c561934e089'
T_LIST_UINT_SHORT = 'System.Collections.Generic.List`1[[System.UInt32]]'
TH_LDC, TH_LDARG, TH_LDLOC, TH_STLOC = (143, 164, 72, 36)
TH_LDFLD, TH_STFLD = (167, 75)
TH_CALL, TH_CALLVIRT = (122, 138)
TH_CEQ, TH_BRFALSE, TH_BRTRUE, TH_RET, TH_HEADER = (166, 134, 127, 173, 146)

class ThReader(object):
    def __init__(self, data): self.d, self.p = (data, 0)
    def _need(self, n):
        if self.p + n > len(self.d): raise ValueError('ไฟล์จบก่อนกำหนดที่ตำแหน่ง %d' % self.p)
    def u8(self):
        self._need(1)
        v = self.d[self.p]
        self.p += 1
        return v
    def i32(self):
        self._need(4)
        v = struct.unpack_from('<i', self.d, self.p)[0]
        self.p += 4
        return v
    def u64(self):
        self._need(8)
        v = struct.unpack_from('<Q', self.d, self.p)[0]
        self.p += 8
        return v
    def string(self):
        n = shift = 0
        while True:
            b = self.u8()
            n |= (b & 127) << shift
            shift += 7
            if not b & 128: break
        self._need(n)
        raw = self.d[self.p:self.p + n]
        self.p += n
        return raw.decode('utf-8')

class ThWriter(object):
    def __init__(self): self.b = bytearray()
    def u8(self, v): self.b.append(v & 255)
    def i32(self, v): self.b += struct.pack('<i', v)
    def u64(self, v): self.b += struct.pack('<Q', v)
    def string(self, s):
        raw = s.encode('utf-8')
        n = len(raw)
        while True:
            part = n & 127
            n >>= 7
            if n: self.b.append(part | 128)
            else:
                self.b.append(part)
                break
        self.b += raw

def _th_read_method(r, patched=False):
    m = {'flag': r.u8(), 'type': r.i32(), 'name': r.string()}
    m['params'] = [r.i32() for _ in range(r.i32())]
    m['gen'] = []
    if m['flag'] == 1:
        for _ in range(r.i32()):
            kind = r.u8()
            if kind == 0: m['gen'].append((0, r.i32()))
            elif kind == 1: m['gen'].append((1, [r.u8() for _ in range(r.u8())]))
            else: raise ValueError('generic arg kind=%d ไม่รู้จัก (ตำแหน่ง %d)' % (kind, r.p))
    if patched: m['id'] = r.i32()
    return m

def th_parse_bytes(data):
    r = ThReader(data)
    magic = r.u64()
    if magic != TH_MAGIC_INT: raise ValueError('magic ไม่ตรง (0x%X) - ไม่ใช่ไฟล์ IFix patch หรือไฟล์ถูกเข้ารหัส' % magic)
    m = {'bridge': r.string()}
    m['types'] = [r.string() for _ in range(r.i32())]
    bodies = []
    for _ in range(r.i32()):
        ins = [(r.i32(), r.i32()) for _ in range(r.i32())]
        hs = [tuple((r.i32() for _ in range(6))) for _ in range(r.i32())]
        bodies.append({'ins': ins, 'handlers': hs})
    m['bodies'] = bodies
    m['methods'] = [_th_read_method(r) for _ in range(r.i32())]
    m['strings'] = [r.string() for _ in range(r.i32())]
    fields = []
    for _ in range(r.i32()): fields.append({'flag': r.u8(), 'type': r.i32(), 'name': r.string()})
    m['fields'] = fields
    m['res_a'] = r.i32()
    storeys = []
    for _ in range(r.i32()):
        s = {'fields': [r.i32() for _ in range(r.i32())], 'ctor': r.i32()}
        s['list_a'] = [r.i32() for _ in range(r.i32())]
        s['list_b'] = [r.i32() for _ in range(r.i32())]
        s['list_c'] = [r.i32() for _ in range(r.i32())]
        storeys.append(s)
    m['storeys'] = storeys
    m['wrappers'] = r.string()
    m['suffix'] = r.string()
    m['patched'] = [_th_read_method(r, True) for _ in range(r.i32())]
    m['trailer'] = r.i32()
    if r.p != len(data): raise ValueError('อ่านจบที่ %d แต่ไฟล์ยาว %d - โครงสร้างไม่ตรง' % (r.p, len(data)))
    return m

def _th_write_method(w, m, patched=False):
    w.u8(m['flag'])
    w.i32(m['type'])
    w.string(m['name'])
    w.i32(len(m['params']))
    for t in m['params']: w.i32(t)
    if m['flag'] == 1:
        w.i32(len(m['gen']))
        for kind, val in m['gen']:
            w.u8(kind)
            if kind == 0: w.i32(val)
            else:
                w.u8(len(val))
                for v in val: w.u8(v)
    if patched: w.i32(m['id'])

def th_build_bytes(m):
    w = ThWriter()
    w.u64(TH_MAGIC_INT)
    w.string(m['bridge'])
    w.i32(len(m['types']))
    for t in m['types']: w.string(t)
    w.i32(len(m['bodies']))
    for b in m['bodies']:
        w.i32(len(b['ins']))
        for c, o in b['ins']:
            w.i32(c)
            w.i32(o)
        w.i32(len(b['handlers']))
        for h in b['handlers']:
            for v in h: w.i32(v)
    w.i32(len(m['methods']))
    for x in m['methods']: _th_write_method(w, x)
    w.i32(len(m['strings']))
    for s in m['strings']: w.string(s)
    w.i32(len(m['fields']))
    for f in m['fields']:
        w.u8(f['flag'])
        w.i32(f['type'])
        w.string(f['name'])
    w.i32(m['res_a'])
    w.i32(len(m['storeys']))
    for s in m['storeys']:
        w.i32(len(s['fields']))
        for v in s['fields']: w.i32(v)
        w.i32(s['ctor'])
        for key in ('list_a', 'list_b', 'list_c'):
            w.i32(len(s[key]))
            for v in s[key]: w.i32(v)
    w.string(m['wrappers'])
    w.string(m['suffix'])
    w.i32(len(m['patched']))
    for x in m['patched']: _th_write_method(w, x, True)
    w.i32(m['trailer'])
    return bytes(w.b)

def _th_put(el, s):
    if s == '': return
    if _TH_BAD_XML.search(s): el.set('b64', _th_b64.b64encode(s.encode('utf-8')).decode('ascii'))
    else: el.text = s

def _th_get(el):
    b = el.get('b64')
    return _th_b64.b64decode(b).decode('utf-8') if b is not None else el.text or ''
def _th_short(full): return _TH_TYPE_RE.sub('', full)
def _th_ints(lst): return ','.join((str(v) for v in lst))

def _th_unints(s):
    s = (s or '').strip()
    return [int(v) for v in s.split(',')] if s else []

def _th_add_params(parent, params):
    pe = ET.SubElement(parent, 'Params', count=str(len(params)))
    for t in params: ET.SubElement(pe, 'Param', type=str(t))

def _th_add_gen(parent, gen):
    ge = ET.SubElement(parent, 'GenericArgs', count=str(len(gen)))
    for kind, val in gen:
        if kind == 0: ET.SubElement(ge, 'Arg', kind='0', type=str(val))
        else: ET.SubElement(ge, 'Arg', kind='1', types=' '.join((str(v) for v in val)))

def th_model_to_xml(m):
    root = ET.Element('IFixPatch', magic='0x%016X' % TH_MAGIC_INT)
    _th_put(ET.SubElement(root, 'InterfaceBridge'), m['bridge'])
    te = ET.SubElement(root, 'ExternTypes', count=str(len(m['types'])))
    for i, t in enumerate(m['types']): _th_put(ET.SubElement(te, 'Type', index=str(i)), t)
    be = ET.SubElement(root, 'MethodBodies', count=str(len(m['bodies'])))
    for i, b in enumerate(m['bodies']):
        bx = ET.SubElement(be, 'Body', index=str(i))
        ie = ET.SubElement(bx, 'Instructions', count=str(len(b['ins'])))
        for c, o in b['ins']: ET.SubElement(ie, 'I', c=str(c), o=str(o))
        he = ET.SubElement(bx, 'ExceptionHandlers', count=str(len(b['handlers'])))
        for h in b['handlers']: ET.SubElement(he, 'Handler', v=' '.join((str(v) for v in h)))
    me = ET.SubElement(root, 'ExternMethods', count=str(len(m['methods'])))
    for i, x in enumerate(m['methods']):
        mx = ET.SubElement(me, 'Method', index=str(i), flag=str(x['flag']), declaringType=str(x['type']), declaringTypeName=_th_short(m['types'][x['type']]), name=x['name'])
        _th_add_params(mx, x['params'])
        if x['flag'] == 1: _th_add_gen(mx, x['gen'])
    se = ET.SubElement(root, 'InternStrings', count=str(len(m['strings'])))
    for i, s in enumerate(m['strings']): _th_put(ET.SubElement(se, 'String', index=str(i)), s)
    fe = ET.SubElement(root, 'ExternFields', count=str(len(m['fields'])))
    for i, f in enumerate(m['fields']): ET.SubElement(fe, 'Field', index=str(i), flag=str(f['flag']), declaringType=str(f['type']), declaringTypeName=_th_short(m['types'][f['type']]), name=f['name'])
    re_ = ET.SubElement(root, 'Reserved', a=str(m['res_a']), b=str(len(m['storeys'])))
    for s in m['storeys']: ET.SubElement(re_, 'Storey', ctor=str(s['ctor']), fields=_th_ints(s['fields']), listA=_th_ints(s['list_a']), listB=_th_ints(s['list_b']), listC=_th_ints(s['list_c']))
    _th_put(ET.SubElement(root, 'WrappersManager'), m['wrappers'])
    _th_put(ET.SubElement(root, 'AssemblySuffix'), m['suffix'])
    pe = ET.SubElement(root, 'PatchedMethods', count=str(len(m['patched'])))
    for i, x in enumerate(m['patched']):
        px = ET.SubElement(pe, 'PatchedMethod', index=str(i), flag=str(x['flag']), declaringType=str(x['type']), declaringTypeName=_th_short(m['types'][x['type']]), name=x['name'], id=str(x['id']))
        _th_add_params(px, x['params'])
        if x['flag'] == 1: _th_add_gen(px, x['gen'])
    ET.SubElement(root, 'Trailer', value=str(m['trailer']))
    return root

def _th_need(root, tag):
    el = root.find(tag)
    if el is None: raise ValueError('XML ไม่มีแท็ก <%s>' % tag)
    return el

def _th_read_params(el):
    pe = el.find('Params')
    return [] if pe is None else [int(p.get('type')) for p in pe.findall('Param')]

def _th_read_gen(el):
    gen = []
    ge = el.find('GenericArgs')
    if ge is not None:
        for a in ge.findall('Arg'):
            if int(a.get('kind')) == 0: gen.append((0, int(a.get('type'))))
            else: gen.append((1, [int(v) for v in (a.get('types') or '').split()]))
    return gen

def th_xml_to_model(root):
    if root.tag != 'IFixPatch': raise ValueError('ไม่ใช่ XML ของ IFixPatch (root = <%s>)' % root.tag)
    m = {'bridge': _th_get(_th_need(root, 'InterfaceBridge')), 'types': [_th_get(t) for t in _th_need(root, 'ExternTypes').findall('Type')]}
    bodies = []
    for b in _th_need(root, 'MethodBodies').findall('Body'):
        ins = [(int(i.get('c')), int(i.get('o'))) for i in _th_need(b, 'Instructions').findall('I')]
        hs = []
        he = b.find('ExceptionHandlers')
        if he is not None:
            for h in he.findall('Handler'):
                vals = tuple((int(v) for v in h.get('v').split()))
                if len(vals) != 6: raise ValueError('<Handler v=...> ต้องมีตัวเลข 6 ตัว')
                hs.append(vals)
        bodies.append({'ins': ins, 'handlers': hs})
    m['bodies'] = bodies
    m['methods'] = [{'flag': int(x.get('flag')), 'type': int(x.get('declaringType')), 'name': x.get('name'), 'params': _th_read_params(x), 'gen': _th_read_gen(x)} for x in _th_need(root, 'ExternMethods').findall('Method')]
    m['strings'] = [_th_get(s) for s in _th_need(root, 'InternStrings').findall('String')]
    m['fields'] = [{'flag': int(f.get('flag')), 'type': int(f.get('declaringType')), 'name': f.get('name')} for f in _th_need(root, 'ExternFields').findall('Field')]
    res = _th_need(root, 'Reserved')
    m['res_a'] = int(res.get('a'))
    m['storeys'] = [{'ctor': int(s.get('ctor')), 'fields': _th_unints(s.get('fields')), 'list_a': _th_unints(s.get('listA')), 'list_b': _th_unints(s.get('listB')), 'list_c': _th_unints(s.get('listC'))} for s in res.findall('Storey')]
    m['wrappers'] = _th_get(_th_need(root, 'WrappersManager'))
    m['suffix'] = _th_get(_th_need(root, 'AssemblySuffix'))
    m['patched'] = [{'flag': int(x.get('flag')), 'type': int(x.get('declaringType')), 'name': x.get('name'), 'params': _th_read_params(x), 'gen': _th_read_gen(x), 'id': int(x.get('id'))} for x in _th_need(root, 'PatchedMethods').findall('PatchedMethod')]
    m['trailer'] = int(_th_need(root, 'Trailer').get('value'))
    return m

def run_ifix(name, patch):
    src = find_file(name)
    if src is None: return []
    original = src.read_bytes()
    meta = None
    data = original
    try:
        if original[:4] == HS_MAGIC:
            meta = hs_decode(src)
            data = meta['plain']
            ui.info(f'{name}.bytes : ถอดรหัส AES-{len(meta['key']) * 8} {meta['mode'].upper()}' + ('' if meta['how'] == 'raw' else ' + ' + meta['how']), src)
        root = th_model_to_xml(th_parse_bytes(data))
        if th_build_bytes(th_xml_to_model(root)) != data: _die(f'{name}: แปลงเป็น XML แล้วย้อนกลับไม่ตรงต้นฉบับ - หยุดเพื่อกันไฟล์เสีย')
        result = patch(root)
        out = th_build_bytes(th_xml_to_model(root))
        _IFIX_CHANGED[name] = out != data
        if meta is not None: out = hs_encode(out, meta)
        src.write_bytes(out)
        return result
    except BaseException:
        src.write_bytes(original)
        raise

def th_set_count(root, sec):
    node = root.find(sec)
    node.set('count', str(len(list(node))))

def th_find_type(root, prefix):
    for e in root.find('ExternTypes'):
        if (e.text or '').startswith(prefix): return int(e.attrib['index'])
    return None

def th_add_type(root, text):
    node = root.find('ExternTypes')
    idx = len(list(node))
    ET.SubElement(node, 'Type', {'index': str(idx)}).text = text
    th_set_count(root, 'ExternTypes')
    return idx

def th_get_or_add_type(root, prefix, full_text):
    idx = th_find_type(root, prefix)
    return idx if idx is not None else th_add_type(root, full_text)

def th_type_index(root, prefix):
    i = th_find_type(root, prefix)
    if i is None: _die('ไม่พบ type: ' + prefix)
    return i

def th_get_or_add_method(root, type_idx, type_name, name, param_types):
    node = root.find('ExternMethods')
    for e in node:
        if e.attrib.get('declaringTypeName') == type_name and e.attrib.get('name') == name:
            if [p.attrib['type'] for p in e.find('Params')] == [str(x) for x in param_types]: return int(e.attrib['index'])
    idx = len(list(node))
    m = ET.SubElement(node, 'Method', {'index': str(idx), 'flag': '0', 'declaringType': str(type_idx), 'declaringTypeName': type_name, 'name': name})
    ps = ET.SubElement(m, 'Params', {'count': str(len(param_types))})
    for t in param_types: ET.SubElement(ps, 'Param', {'type': str(t)})
    th_set_count(root, 'ExternMethods')
    return idx

def th_get_or_add_field(root, type_idx, type_name, name):
    node = root.find('ExternFields')
    for e in node:
        if e.attrib.get('declaringTypeName') == type_name and e.attrib.get('name') == name: return int(e.attrib['index'])
    idx = len(list(node))
    ET.SubElement(node, 'Field', {'index': str(idx), 'flag': '0', 'declaringType': str(type_idx), 'declaringTypeName': type_name, 'name': name})
    th_set_count(root, 'ExternFields')
    return idx

def th_find_field(root, type_name, name):
    for e in root.find('ExternFields'):
        if e.attrib.get('declaringTypeName') == type_name and e.attrib.get('name') == name: return int(e.attrib['index'])
    return None

def th_find_method(root, type_name, name):
    for e in root.find('ExternMethods'):
        if e.attrib.get('declaringTypeName') == type_name and e.attrib.get('name') == name: return int(e.attrib['index'])
    return None

def th_make_body(root, instrs, index=None):
    bodies = root.find('MethodBodies')
    if index is None:
        index = len(list(bodies))
        body = ET.SubElement(bodies, 'Body', {'index': str(index)})
        ET.SubElement(body, 'Instructions')
        ET.SubElement(body, 'ExceptionHandlers', {'count': '0'})
    else: body = bodies[index]
    ins = body.find('Instructions')
    for ch in list(ins): ins.remove(ch)
    for c, o in instrs: ET.SubElement(ins, 'I', {'c': str(c), 'o': str(o)})
    ins.set('count', str(len(instrs)))
    th_set_count(root, 'MethodBodies')
    return index

def th_install_patch(root, type_idx, type_name, name, params, instrs):
    pm = root.find('PatchedMethods')
    ids = [p.attrib['id'] for p in pm]
    for p in pm:
        if p.attrib.get('declaringTypeName') == type_name and p.attrib.get('name') == name:
            if ids.count(p.attrib['id']) > 1: _die('%s.%s ใช้ id=%s ซ้ำกับเมธอดอื่น (body ของอีกเมธอดถูกทับไปแล้ว) -> ใช้ไฟล์ต้นฉบับที่ยังไม่โดนแก้' % (type_name, name, p.attrib['id']))
            th_make_body(root, instrs, int(p.attrib['id']))
            return 'อัปเดต'
    body_idx = th_make_body(root, instrs)
    new = ET.SubElement(pm, 'PatchedMethod', {'index': '0', 'flag': '0', 'declaringType': str(type_idx), 'declaringTypeName': type_name, 'name': name, 'id': str(body_idx)})
    new.set('index', str(len(list(pm)) - 1))
    ps = ET.SubElement(new, 'Params', {'count': str(len(params))})
    for t in params: ET.SubElement(ps, 'Param', {'type': str(t)})
    th_set_count(root, 'PatchedMethods')
    return 'เพิ่มใหม่'

def th_host_prologue(root):
    host_idx = th_find_method(root, 'Kyrios.KyriosFramework', 'get_hostLogic')
    cap_idx = th_find_field(root, T_PLAYERBASE, 'CaptainId')
    if host_idx is None or cap_idx is None: _die('HeroSkin_1: ไม่พบ KyriosFramework.get_hostLogic หรือ PlayerBase.CaptainId (Game Update!??)')
    virt = None
    for b in root.find('MethodBodies'):
        ins = [(int(i.attrib['c']), int(i.attrib['o'])) for i in b.find('Instructions')]
        for k in range(len(ins) - 2):
            if ins[k] == (TH_CALL, host_idx) and ins[k + 1][0] == TH_CALLVIRT and (ins[k + 2] == (TH_LDFLD, cap_idx)):
                virt = ins[k + 1][1]
                break
        if virt is not None: break
    if virt is None:
        virt = 65565
        ui.warn('ไม่เจอแพตเทิร์น hostLogic.hostPlayer ในไฟล์ ใช้ค่าจากไฟล์ตัวอย่าง (%d)' % virt)
    return (host_idx, virt, cap_idx)

def th_chain_body(prologue, pairs, default=0):
    ins = list(prologue)
    for hero, val in pairs: ins += [(TH_LDLOC, 0), (TH_LDC, hero), (TH_CEQ, 0), (TH_BRFALSE, 3), (TH_LDC, val), (TH_RET, 1)]
    ins += [(TH_LDC, default), (TH_RET, 1)]
    return ins

def patch_personal_button(entries):
    def patch(root):
        host_idx, virt, cap_idx = th_host_prologue(root)
        prologue = [(TH_HEADER, 196616), (TH_LDC, 0), (TH_STLOC, 0), (TH_CALL, host_idx), (TH_STLOC, 1), (TH_LDLOC, 1), (TH_BRFALSE, 9), (TH_LDLOC, 1), (TH_CALLVIRT, virt), (TH_STLOC, 2), (TH_LDLOC, 2), (TH_BRFALSE, 4), (TH_LDLOC, 2), (TH_LDFLD, cap_idx), (TH_STLOC, 0)]
        tidx = th_type_index(root, T_PERSONAL_BTN + ',')
        is_open = [(e['hero'], 1) for e in entries]
        btn_id = [(e['hero'], e['skin']) for e in entries]
        full = [(e['hero'], 1) for e in entries if e['full']]
        out = [('IsOpen', th_install_patch(root, tidx, T_PERSONAL_BTN, 'IsOpen', [], th_chain_body(prologue, is_open))), ('get_PersonalBtnId', th_install_patch(root, tidx, T_PERSONAL_BTN, 'get_PersonalBtnId', [], th_chain_body(prologue, btn_id)))]
        if full: out.append(('IsUseFullAxis', th_install_patch(root, tidx, T_PERSONAL_BTN, 'IsUseFullAxis', [], th_chain_body(prologue, full))))
        else: out.append(('IsUseFullAxis', 'ข้าม (ไม่มีสกินที่ใช้ FullAxis จึงไม่แตะของเดิมในเกม)'))
        return out
    return patch

def patch_add_hero(entries):
    def patch(root):
        t_uint = th_type_index(root, 'System.UInt32,')
        t_bool = th_type_index(root, 'System.Boolean,')
        t_pb = th_get_or_add_type(root, T_PLAYERBASE + ',', T_PLAYERBASE + ', Project.Plugins_d, Version=1.0.0.0, Culture=neutral, PublicKeyToken=null')
        t_list = th_get_or_add_type(root, 'System.Collections.Generic.List`1[[System.UInt32,', T_LIST_UINT_FULL)
        m_contains = th_get_or_add_method(root, t_list, T_LIST_UINT_SHORT, 'Contains', [t_uint])
        m_add = th_get_or_add_method(root, t_list, T_LIST_UINT_SHORT, 'Add', [t_uint])
        m_added = th_get_or_add_method(root, t_pb, T_PLAYERBASE, 'OnAddedHero', [t_uint, t_bool, t_uint, t_bool])
        m_count = th_get_or_add_method(root, t_list, T_LIST_UINT_SHORT, 'get_Count', [])
        f_ids = th_get_or_add_field(root, t_pb, T_PLAYERBASE, '_heroIds')
        f_cap = th_get_or_add_field(root, t_pb, T_PLAYERBASE, 'CaptainId')
        f_bid = th_get_or_add_field(root, t_pb, T_PLAYERBASE, 'broadcastID')
        f_pbtn = th_get_or_add_field(root, t_pb, T_PLAYERBASE, 'PersonalButtonID')
        L, A, F, C, R_ = (TH_LDARG, TH_LDC, TH_LDFLD, TH_CALL, TH_RET)
        ins = [(TH_HEADER, 5), (L, 1), (TH_BRTRUE, 2), (R_, 0), (L, 0), (F, f_ids), (L, 1), (C, 2 << 16 | m_contains), (TH_BRFALSE, 2), (R_, 0), (L, 0), (F, f_ids), (L, 1), (C, 2 << 16 | m_add), (L, 0), (L, 1), (L, 2), (L, 3), (L, 4), (C, 5 << 16 | m_added), (L, 0), (F, f_ids), (C, 1 << 16 | m_count), (A, 1), (TH_CEQ, 0), (TH_BRFALSE, 4), (L, 0), (L, 1), (TH_STFLD, f_cap)]
        for e in entries:
            sets = []
            if e['pb'] is not None: sets.append((f_pbtn, e['pb']))
            if e['bid'] is not None: sets.append((f_bid, e['bid']))
            if not sets: continue
            block = []
            for fld, val in sets: block += [(L, 0), (A, val), (TH_STFLD, fld)]
            block += [(R_, 0)]
            ins += [(L, 1), (A, e['hero']), (TH_CEQ, 0), (TH_BRFALSE, len(block) + 1)] + block
        ins += [(R_, 0)]
        return [('AddHero', th_install_patch(root, t_pb, T_PLAYERBASE, 'AddHero', [t_uint, t_bool, t_uint, t_bool], ins))]
    return patch

def _th_rank(skin):
    both = skin in SKIN_BUTTON and skin in SKIN_BILL
    anyd = skin in SKIN_BUTTON or skin in SKIN_BILL
    return (both, anyd, skin)

def th_build_entries(skins):
    cands = {}
    for skin in sorted(skins): cands.setdefault(skin // 100, []).append(skin)
    dup_skins, dup_heroes, entries = (0, 0, [])
    for hero in sorted(cands):
        lst = cands[hero]
        best = max(lst, key=_th_rank)
        if len(lst) > 1:
            dup_skins += len(lst) - 1
            dup_heroes += 1
        entries.append({'hero': hero, 'skin': best, 'pb': SKIN_BUTTON.get(best), 'bid': SKIN_BILL.get(best), 'full': hero in FULL_AXIS_HEROES})
    if dup_skins: ui.warn(f'{dup_heroes} ฮีโร่มีหลายสกิน -> เลือกสกินที่มีค่าในตารางก่อน (ไม่มีก็เลขสูงสุด) ข้ามอีก {dup_skins} สกิน เพราะเกมคืนไอดีสกินได้ฮีโร่ละ 1 ตัว')
    return entries
BILL_TARGETS = [('ResBillboardCfg', 'SkinID', True), ('ResBillboardSkinCfg', 'SkinIDs', False)]
HEADER_SIZE = 140
MSES_MAGIC = b'MSES'
ZSTD_HEADER = b'"J\x00\xef'
ZSTD_FRAME = b'(\xb5/\xfd'
SCHEMAS = {'ResBillboardCfg': [('ID', 'u32'), ('Type', 'u32'), ('Flag1', 'u8'), ('BillboardID', 'u32'), ('Flag2', 'u8'), ('Flag3', 'u8'), ('Name', 'str'), ('SkinID', 'u32'), ('Extra', 'u32')], 'ResBillboardSkinCfg': [('BillboardID', 'u32'), ('SkinIDs', 'u32list')]}

def decompress_data(data: bytes) -> Optional[bytes]:
    if not HAS_ZSTD: return None
    start = data.find(ZSTD_FRAME)
    if start == -1: return None
    payload = data[start:]
    def attempt(dctx):
        for fn in (lambda: dctx.stream_reader(BytesIO(payload)).read(), lambda: dctx.decompressobj().decompress(payload), lambda: dctx.decompress(payload)):
            try:
                out = fn()
                if out: return out
            except Exception: pass
        return None
    return attempt(zstd.ZstdDecompressor())

def read_record(buf: bytes, schema) -> list:
    pos, out = (0, [])
    for fname, ftype in schema:
        if ftype == 'u8':
            out.append((fname, ftype, str(buf[pos])))
            pos += 1
        elif ftype == 'u32':
            out.append((fname, ftype, str(struct.unpack_from('<I', buf, pos)[0])))
            pos += 4
        elif ftype == 'str':
            n = struct.unpack_from('<I', buf, pos)[0]
            pos += 4
            out.append((fname, ftype, buf[pos:pos + n].rstrip(b'\x00').decode('utf-8')))
            pos += n
        elif ftype == 'u32list':
            n = struct.unpack_from('<I', buf, pos)[0]
            pos += 4
            out.append((fname, ftype, list(struct.unpack_from('<%dI' % n, buf, pos))))
            pos += 4 * n
    if pos != len(buf): raise ValueError('schema ไม่ตรง (เหลือ %d bytes)' % (len(buf) - pos))
    return out

def write_record(rec_el, schema) -> bytes:
    b = bytearray()
    for fname, ftype in schema:
        el = rec_el.find(fname)
        if el is None: raise ValueError('ขาด field <%s>' % fname)
        text = (el.text or '').strip()
        if ftype == 'u8': b += struct.pack('<B', int(text or 0))
        elif ftype == 'u32': b += struct.pack('<I', int(text or 0))
        elif ftype == 'str':
            s = text.encode('utf-8') + b'\x00'
            b += struct.pack('<I', len(s)) + s
        elif ftype == 'u32list':
            items = el.findall('Item')
            if items: vals = [int(v.text) for v in items]
            else: vals = [int(v.strip()) for v in text.split(',') if v.strip()]
            b += struct.pack('<I', len(vals)) + struct.pack('<%dI' % len(vals), *vals)
    return bytes(b)

def save_xml(root, path):
    pretty = minidom.parseString(ET.tostring(root, encoding='utf-8')).toprettyxml(indent='  ')
    lines = [l for l in pretty.splitlines() if l.strip()]
    lines[0] = '<?xml version="1.0" encoding="utf-8"?>'
    Path(path).write_text('\n'.join(lines) + '\n', encoding='utf-8')

def mses_to_xml(data: bytes, name: str, xml_out: Path):
    if data[:4] != MSES_MAGIC: _die(f'ไม่ใช่ไฟล์ MSES: {name}')
    version, unk, _count = struct.unpack_from('<3I', data, 4)
    schema = SCHEMAS.get(name)
    root = ET.Element('MSES', {'name': name, 'version': str(version), 'unknown': str(unk), 'block10': data[16:64].hex(), 'encoding': data[64:96].rstrip(b'\x00').decode(), 'tail80': data[128:HEADER_SIZE].hex()})
    pos = HEADER_SIZE
    while pos + 4 <= len(data):
        ln = struct.unpack_from('<I', data, pos)[0]
        body = data[pos + 4:pos + 4 + ln]
        pos += 4 + ln
        rec = ET.SubElement(root, 'Xenz')
        try: fields = read_record(body, schema) if schema else None
        except Exception: fields = None
        if fields is None:
            rec.set('raw', body.hex())
            continue
        for fname, ftype, val in fields: ET.SubElement(rec, fname).text = ', '.join(map(str, val)) if ftype == 'u32list' else val
    save_xml(root, xml_out)

def xml_to_mses(xml_in: Path, bytes_out: Path):
    root = ET.parse(xml_in).getroot()
    schema = SCHEMAS.get(root.get('name'))
    body, recs = (bytearray(), root.findall('Xenz'))
    for r in recs:
        if r.get('raw') is not None: rec = bytes.fromhex(r.get('raw'))
        elif schema: rec = write_record(r, schema)
        else: _die(f'ไม่รู้จัก schema ของ {root.get('name')}')
        body += struct.pack('<I', len(rec)) + rec
    hdr = bytearray(HEADER_SIZE)
    hdr[0:4] = MSES_MAGIC
    struct.pack_into('<3I', hdr, 4, int(root.get('version', 7)), int(root.get('unknown', 0)), len(recs))
    hdr[16:64] = bytes.fromhex(root.get('block10', '61' * 32 + '00' * 16))
    enc = root.get('encoding', 'UTF-8').encode()
    hdr[64:64 + len(enc)] = enc
    hdr[96:128] = hashlib.md5(body).hexdigest().encode()
    hdr[128:HEADER_SIZE] = bytes.fromhex(root.get('tail80', '000000008c00000000000000'))
    bytes_out.parent.mkdir(parents=True, exist_ok=True)
    bytes_out.write_bytes(bytes(hdr) + bytes(body))

def prepare_bill_xml(name: str):
    src = find_file(name)
    if src is None: return (None, None)
    raw = src.read_bytes()
    data = raw if raw[:4] == MSES_MAGIC else decompress_data(raw)
    if data is None: _die(f'{name}: decompress ไม่ได้ (pip install zstandard ?)')
    xml_path = src.with_suffix('.xml')
    mses_to_xml(data, name, xml_path)
    return (xml_path, src)

def find_entry(root, bill_id: int, need_name: bool):
    for x in root.findall('Xenz'):
        try:
            if int(x.findtext('BillboardID', '-1')) != bill_id: continue
        except ValueError: continue
        if need_name and (not (x.findtext('Name') or '').strip()): continue
        return x
    return None

def zero_last2(entry, tag: str):
    el = entry.find(tag)
    try: vals = [int(v) for v in (el.text or '').split(',')]
    except (AttributeError, ValueError): return None
    new = [v // 100 * 100 for v in vals]
    old_s, new_s = (', '.join(map(str, vals)), ', '.join(map(str, new)))
    el.text = new_s
    return (old_s, new_s)

def run_billboard(bill_ids):
    summary = {b: ['', []] for b in bill_ids}
    for name, tag, need_name in BILL_TARGETS:
        xml_path, bytes_out = prepare_bill_xml(name)
        if xml_path is None:
            for b in bill_ids: summary[b][1].append(f'{name}: ไม่พบไฟล์ต้นฉบับ')
            continue
        try:
            root = ET.parse(xml_path).getroot()
            changed = False
            for b in bill_ids:
                entry = find_entry(root, b, need_name)
                if entry is None:
                    summary[b][1].append(f'{name}: ไม่พบ BillboardID')
                    continue
                summary[b][0] = summary[b][0] or (entry.findtext('Name') or '').strip()
                res = zero_last2(entry, tag)
                if res is None: summary[b][1].append(f'{name}: {tag} ไม่ใช่ตัวเลข')
                elif res[0] == res[1]: summary[b][1].append(f'{name}: {tag} {res[0]} (ลงท้าย 00 อยู่แล้ว)')
                else:
                    changed = True
                    summary[b][1].append(f'{name}: {tag} {res[0]} -> {res[1]}')
            if changed:
                save_xml(root, xml_path)
                xml_to_mses(xml_path, bytes_out)
            elif not bytes_out.exists(): xml_to_mses(xml_path, bytes_out)
        finally: xml_path.unlink(missing_ok=True)
    return summary

def find_img_dir():
    for n in IMG_DIR_NAMES:
        if (HERE / n).is_dir(): return HERE / n
    d = HERE / IMG_DIR_NAMES[0]
    d.mkdir(exist_ok=True)
    return d

def read_skins(argv):
    if argv: names = argv
    else:
        d = find_img_dir()
        names = [p.stem for p in sorted(d.iterdir()) if p.suffix.lower() in IMG_EXTS]
    skins = []
    for n in names:
        n = n.strip()
        if not n.isdigit() or len(n) < 4: ui.warn(f"ข้ามไฟล์ '{n}' (ชื่อไฟล์ต้องเป็นเลขสกิน เช่น 15009.jpg)", find_img_dir())
        elif int(n) not in skins: skins.append(int(n))
    return skins

def _in_thanos(name):
    try:
        p = find_file(name)
        return p is not None and HERE / 'Thanos' in p.parents
    except Exception: return False

def main():
    global _THANOS_CHECKED
    if find_file('HeroSkin_1') is None:
        ui.STAGES -= 1
        return
    ui.stage('แพตช์ HeroSkin (ifix) / Billboard')
    skins = read_skins(sys.argv[1:])
    if not skins: _die('ไม่พบรูปสกินใน Tasks', find_img_dir())
    entries = th_build_entries(skins)
    shown = [s for s in dict.fromkeys(skins) if len(str(s)) == 5]
    if shown: ui.skin(', '.join(map(str, shown)))
    no_ref = [e['skin'] for e in entries if e['pb'] is None and e['bid'] is None]
    if no_ref: ui.warn('สกินที่ไม่มีค่า PB/BID ในตาราง (เปิดปุ่ม+ใส่ไอดีสกินให้ แต่ไม่ตั้ง PersonalButtonID/broadcastID): ' + ', '.join(map(str, no_ref)))
    r1 = run_ifix('HeroSkin_1', patch_personal_button(entries))
    if _in_thanos('HeroSkin_1') and _IFIX_CHANGED.get('HeroSkin_1'): _THANOS_EDITED.add('HeroSkin_1')
    r2 = []
    if any((e['pb'] is not None or e['bid'] is not None for e in entries)):
        r2 = run_ifix('HeroSkin_2', patch_add_hero(entries))
        if _in_thanos('HeroSkin_2') and _IFIX_CHANGED.get('HeroSkin_2'): _THANOS_EDITED.add('HeroSkin_2')
    else: ui.info('HeroSkin_2: ไม่มีปุ่ม/ป้ายให้แก้ → ข้าม (ไม่ใส่ใน ZIP)')
    _THANOS_CHECKED = True
    bill_ids = list(dict.fromkeys((e['bid'] for e in entries if e['bid'] is not None)))
    summary = run_billboard(bill_ids) if bill_ids else {}
    ui.info('เสร็จ: HeroSkin_1 / HeroSkin_2')
    for what, st in (r1 or []) + (r2 or []): ui.info(f'  {what} : {st}')
    for b, (label, lines) in summary.items():
        lines = [ln for ln in lines if 'ไม่พบไฟล์' not in ln]
        if not lines: continue
        ui.info(f'Billboard {b}' + (f' ({label})' if label else ''))
        for ln in lines:
            if 'ไม่พบ' in ln or 'ไม่ใช่ตัวเลข' in ln: ui.warn('  ' + ln)
            else: ui.info('  ' + ln)
databin_prepare()
if __name__ == '__main__': main()
SENIOR_REL = os.path.join('Databin', 'Client', 'Actor', 'ResSkinSeniorLabelCfg.bytes')

class SeniorLabel:
    headS = 140
    md5Pos = 96
    def __init__(self, data): self.data = data
    def replaceSkin(self, skinId):
        baseSkin = skinId // 100 * 100
        if baseSkin == skinId: return 0
        head = self.data[:self.headS]
        body = self.data[self.headS:]
        oldBody = body
        hits = 0
        if skinId <= 65535:
            oldHex = struct.pack('<H', skinId)
            newHex = struct.pack('<H', baseSkin)
            hits += body.count(oldHex)
            body = body.replace(oldHex, newHex)
        oldStr = str(skinId).encode()
        newStr = str(baseSkin).encode()
        hits += body.count(oldStr)
        body = body.replace(oldStr, newStr)
        if not hits: return 0
        result = bytearray(head + body)
        oldMd5 = hashlib.md5(oldBody).hexdigest().encode()
        if bytes(result[self.md5Pos:self.md5Pos + 32]) == oldMd5: result[self.md5Pos:self.md5Pos + 32] = hashlib.md5(body).hexdigest().encode()
        self.data = bytes(result)
        return hits

def senior_label_main():
    global _SENIOR_EDITED
    ui.stage('แก้ ResSkinSeniorLabelCfg.bytes')
    path = Path(DevicePath) / SENIOR_REL
    if not path.is_file():
        ui.warn('ไม่พบ ResSkinSeniorLabelCfg.bytes ใน Resources → ข้าม', str(path))
        return
    original = path.read_bytes()
    try:
        meta, zprefix, data = (None, None, original)
        if original[:4] == HS_MAGIC:
            meta = hs_decode(path)
            data = meta['plain']
            ui.info(f'ResSkinSeniorLabelCfg.bytes : ถอดรหัส AES-{len(meta['key']) * 8} {meta['mode'].upper()}' + ('' if meta['how'] == 'raw' else ' + ' + meta['how']), path)
        zpos = data.find(K_ZMAGIC, 0, 32)
        if zpos >= 0:
            dec = k_decompress(data)
            if dec is not None: zprefix, data = (data[:zpos], dec)
        if len(data) < SeniorLabel.headS: raise ValueError('โครงสร้างไฟล์ไม่ตรง (สั้นกว่า header 0x8C)')
        label = SeniorLabel(data)
        changed = 0
        for skin in k_task_skins(): changed += label.replaceSkin(skin)
        if not changed:
            _SENIOR_EDITED = False
            ui.info('ResSkinSeniorLabelCfg.bytes ไม่พบเลขสกิน → จะลบออกก่อนบีบอัด', path)
            return
        out = label.data
        if zprefix is not None: out = k_pack_like(out, zprefix)
        if meta is not None: out = hs_encode(out, meta)
        path.write_bytes(out)
        _SENIOR_EDITED = True
        ui.editing(str(path), 'แก้ไข', force=True)
        ui.info(f'แก้ ResSkinSeniorLabelCfg.bytes {changed} จุด', path)
    except BaseException as e:
        path.write_bytes(original)
        _SENIOR_EDITED = False
        if isinstance(e, (KeyboardInterrupt, SystemExit)): raise
        ui.error(f'แก้ ResSkinSeniorLabelCfg.bytes ไม่สำเร็จ: {e}', path)

def hero_skin_cover_swap():
    'โหมด 1 เท่านั้น: สลับเลข 2 ไบต์ (little-endian) ระหว่างสกิน <-> สกินฐาน\n    ใน heroSkin.bytes เช่น 10620 <-> 10600 ทำตอนไฟล์ยังไม่บีบอัด (ก่อน k_finalize)'
    path = os.path.join('Databin', 'Client', 'Actor', 'heroSkin.bytes')
    if not os.path.isfile(path):
        ui.warn('ไม่พบ heroSkin.bytes → ข้าม', path)
        return 0
    with open(path, 'rb') as f: data = f.read()
    zprefix = None
    zpos = data.find(K_ZMAGIC, 0, 32)
    if zpos >= 0:
        dec = k_decompress(data)
        if dec is None:
            ui.warn('heroSkin.bytes คลายบีบอัดไม่ได้ → ไม่สลับ', path)
            return 0
        zprefix, data = (data[:zpos], dec)
    hs = 140 if data[:4] == b'MSES' else 0
    head, body = (data[:hs], data[hs:])
    total = 0
    usedBase = set()
    for skin in k_task_skins():
        baseSkin = skin // 100 * 100
        if baseSkin == skin or skin > 65535: continue
        if baseSkin in usedBase:
            ui.warn(f'สกิน {skin} ใช้สกินฐาน {baseSkin} ซ้ำกับสกินก่อนหน้า → ข้ามการสลับ', path)
            continue
        usedBase.add(baseSkin)
        pSkin = struct.pack('<H', skin)
        pBase = struct.pack('<H', baseSkin)
        pat = re.compile(re.escape(pSkin) + b'|' + re.escape(pBase))
        body, n = pat.subn(lambda m, a=pSkin, b=pBase: b if m.group() == a else a, body)
        total += n
        ui.info(f'  สลับ {skin} <-> {baseSkin} : {n} จุด', path)
    if total:
        out = head + body
        if zprefix is not None: out = k_pack_like(out, zprefix)
        with open(path, 'wb') as f: f.write(out)
        ui.editing(path, 'แก้ไข', force=True)
        ui.info(f'สลับเลขสกิน heroSkin.bytes รวม {total} จุด', path)
    return total
senior_label_main()
if str(_COVER_MODE).strip() == '1':
    ui.info('โหมด 1 (ภาพเคลื่อนไหว) → สลับเลขใน heroSkin.bytes')
    hero_skin_cover_swap()
else: ui.info('โหมด 2 (ภาพไม่เคลื่อนไหว) → ไม่สลับเลขใน heroSkin.bytes')
k_finalize()
