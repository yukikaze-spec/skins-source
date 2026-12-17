import os
import sys
import re
import io
import time
import glob
import shutil
import struct
import hashlib
import zipfile
import platform
import subprocess
import importlib
import binascii as _hs_bin
import itertools as _hs_it
import zlib as _hs_zlib
import gzip as _hs_gzip
import re as _th_re
import math as _hs_math
import base64 as _th_b64
from collections import Counter as _hs_Counter
from io import BytesIO
from pathlib import Path
from typing import Optional, Union, Dict
import xml.etree.ElementTree as ET
from xml.etree.ElementTree import ElementTree, Element, SubElement, tostring
from xml.dom import minidom

py_ver = platform.python_version()


class colors:
    RESET = '\033[0m'
    WHITE = '\033[97m'
    LIGHT_GRAY = '\033[97m'
    DARK_GRAY = '\033[90m'
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'


class SaturnError(Exception):
    pass


banner = f'\n[+] VER: 2.0 ORCA                          ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡇⠀⠀\n[+] Running with Python: {py_ver}         ⣠⡶⣆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⠀⠀⠀⠀⠈⠉⡏⠉⠁\n                                           ⠻⠖⠛⠀⠀⠀⠀⠀⠀⠀⢀⡶⠀⣤⠞⠉⣠⠀⠀⠀⠀⠀⠇⠀⠀\n > AUTHOR: YUKI                         ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠄⣼⢯⣾⣿⣶⣿⣷⠞⠟⠋⠀⠀⠀⠀⠀\n > VER: 2.0                      ⠠⡦⠄⠀⠀⠀⠀⠀⠄⣙⣿⣾⣿⣿⣿⣿⣿⣿⣢⢦⠀⠀⠀⠀⠀\n > discord.gg/MVT4aWJkmN                   ⠀⠀⠀⣤⡄⠀⠀⠀⢀⣸⣿⣿⠿⠿⣻⣿⣿⠿⡇⠠⠀⠀⠀⠀⠀\n                                           ⠀⠀⠀⠀⠀⠀⣤⠷⠻⠋⠀⠀⢀⣼⣿⣿⣯⣼⣿⡏⠀⠀⠀⠀⠀\n                                           ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢰⣾⣿⣿⣿⡿⣯⠀⠄⠀⠀⠀⠀⠀\n                                           ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣻⣿⣴⣼⣿⣿⣿⡧⣠⡤⠀⠀⠀⠀\n                                           ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢬⣷⡟⢻⡛⣽⣿⣿⣧⡿⠆⠀⠀⠀\n                                           ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢿⣿⣾⣇⣻⣷⣾⣯⣭⠀⠀⠀⠀\n                                           ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠹⠿⣿⣾⣿⣿⣡⠀⠀⠀⠀⠀\n                                           ⠀⠀⠀⠀⢰⣀⠀⠀⠀⢀⣠⣄⡀⠀⠀⠿⣿⣿⣿⣟⠁⠀⠀⠀⠀\n                                           ⠀⠀⠀⠀⠸⢿⣋⠅⢠⣿⠍⣻⡟⠀⠀⠀⠀⢸⣿⣿⠯⠀⠀⠀⠀⠀⠀\n                                           ⠀⠀⠀⠀⠀⠉⠇⠈⠈⣿⣇⠋⠀⢀⣺⣿⣿⠋⠁⠀⠀⠀⠀⠀⠀\n                                           ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠛⢷⠳⠾⠟⠍⠃⠀⠀⠀⠀\n'


def clear_screen():
    print('\033[2J\033[H', end='')
    sys.stdout.flush()


def print_banner():
    clear_screen()
    print(banner)


def LoadBanner():
    print_banner()


def saturn_tag(tag, color):
    return f'{colors.LIGHT_GRAY}[{color}{tag}{colors.LIGHT_GRAY}]{colors.RESET}'


def saturn_info(message, path=None):
    tail = f' {colors.DARK_GRAY}>> {colors.DARK_GRAY}{path}' if path else ''
    print(f'{saturn_tag("INFO   ", colors.GREEN)} {colors.DARK_GRAY}{message}{tail}{colors.RESET}')


def saturn_warn(message, path=None):
    tail = f' {colors.YELLOW}>> {path}' if path else ''
    print(f'{saturn_tag("WARN   ", colors.YELLOW)} {colors.DARK_GRAY}{message}{tail}{colors.RESET}')


def saturn_error(message, path=None):
    tail = f' {colors.RED}>> {path}' if path else ''
    print(f'{saturn_tag("ERROR  ", colors.RED)} {colors.DARK_GRAY}{message}{tail}{colors.RESET}')


def saturn_exit(code=0):
    print(colors.RESET, end='')
    sys.exit(code)


def pip(name):
    try:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', name])
    except Exception:
        try:
            from pip._internal.cli.main import main as pip_main
            pip_main(['install', name])
        except Exception:
            pass
    importlib.invalidate_caches()


def module_not_found(name):
    print(f'{colors.LIGHT_GRAY}[{colors.RED}Not found  {colors.LIGHT_GRAY}] {colors.RED}Install Module {name}{colors.RESET}')


def gray(message=''):
    print(f'{colors.DARK_GRAY}{message}{colors.RESET}')


def splash():
    gray('Loading script...')
    gray('wait a moment. . .')
    time.sleep(7)
    print_banner()
    print('')
    print('')
    time.sleep(1.5)
    print_banner()
    saturn_info('Have fun at your future camp!')
    saturn_info('Have fun!')
    time.sleep(1.5)
    print_banner()
    print('')
    print('')
    time.sleep(1.5)


splash()

try:
    from zstandard import ZstdCompressionDict, ZstdCompressor, ZstdDecompressor
    import zstandard as zstd
except ModuleNotFoundError as e:
    module_not_found(e.name)
    saturn_info(f'Installing Module: {e.name}')
    pip(f'{e.name}')
    try:
        from zstandard import ZstdCompressionDict, ZstdCompressor, ZstdDecompressor
        import zstandard as zstd
    except ModuleNotFoundError:
        saturn_error(f'Module Not Found: {e.name}, please exit to try again')
        input()
        saturn_exit()


def zstd_dict():
    return b''


ZSTD_DICT = zstd_dict()
HAS_ZSTD = True

try:
    from tqdm import tqdm
except ModuleNotFoundError as e:
    module_not_found(e.name)
    saturn_info(f'Installing Module: {e.name}')
    pip(f'{e.name}')
    try:
        from tqdm import tqdm
    except ModuleNotFoundError:
        saturn_error(f'Module Not Found: {e.name}, please exit to try again')
        input()
        saturn_exit()

time.sleep(1.5)
LoadBanner()


open_resources_dir = 'Resources'
open_task_dir = 'Tasks'

IMG_EXTS = {'.jpg', '.jpeg', '.png', '.webp'}
K_ZMAGIC = b'\x28\xb5\x2f\xfd'
current_process = ''
list_skins_evo = {11604, 11620, 15004, 16707}

_COPIED = set()
_EDITED = set()


def find_base_dir():
    try:
        here = os.path.dirname(os.path.abspath(__file__))
    except NameError:
        here = os.getcwd()
    for cand in (here, os.getcwd()):
        if os.path.isdir(os.path.join(cand, open_resources_dir)) or os.path.isdir(os.path.join(cand, open_task_dir)):
            return cand
    return here


BASE_DIR = find_base_dir()
HERE = Path(BASE_DIR)
DevicePath = BASE_DIR


def getBaseDir():
    return BASE_DIR


def getResourcesDir():
    return os.path.join(BASE_DIR, open_resources_dir)


def getTaskDir():
    return os.path.join(BASE_DIR, open_task_dir)


def res_path(*parts):
    return os.path.join(getResourcesDir(), *parts)


def work_path(*parts):
    return os.path.join(getBaseDir(), *parts)


def rel_of(path):
    return os.path.relpath(path, getBaseDir()).replace(os.sep, '/')


def mark_edited(path):
    _EDITED.add(os.path.normpath(path))


def is_edited(path):
    return os.path.normpath(path) in _EDITED


def ncols_value():
    try:
        return max(40, min(shutil.get_terminal_size((80, 20)).columns, 90))
    except Exception:
        return 80


ncols = ncols_value()


def progress(keys, title):
    desc = f'{colors.LIGHT_GRAY}[{colors.GREEN}INFO   {colors.LIGHT_GRAY}] {colors.DARK_GRAY}{current_process}{title} {colors.RESET}'
    bar = f'{{desc}} {colors.DARK_GRAY}{{percentage:3.0f}}%{{r_bar}}{colors.RESET}'
    return tqdm(keys, bar_format=bar, desc=desc, ncols=ncols)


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
    zstd_magic = b"\x28\xb5\x2f\xfd"
    try:
        if zstd_magic in data:
            data = data[data.find(zstd_magic):]
            return get_decompressor().decompress(data)
        else:
            compressed = get_compressor().compress(data)
            out = bytearray(compressed)
            out[0:0] = len(data).to_bytes(4, "little")
            out[0:0] = b"\x22\x4a\x00\xef"
            return bytes(out)
    except Exception:
        return data


def _die(message):
    raise ValueError(message)


def k_zdict_refresh():
    global ZSTD_DICT
    ZSTD_DICT = zstd_dict()


def k_decompress(raw):
    pos = raw.find(K_ZMAGIC, 0, 32)
    if pos < 0:
        return None
    payload = raw[pos:]
    contexts = [get_decompressor()]
    if ZSTD_DICT:
        contexts.append(zstd.ZstdDecompressor())
    for dctx in contexts:
        attempts = (
            lambda: dctx.decompressobj().decompress(payload),
            lambda: dctx.stream_reader(BytesIO(payload)).read(),
            lambda: dctx.decompress(payload, max_output_size=len(payload) * 64 + (1 << 20)),
        )
        for fn in attempts:
            try:
                out = fn()
                if out:
                    return out
            except Exception:
                pass
    return None


def k_readable_text(raw):
    if not raw:
        return False
    head = raw[:4096]
    if b'\x00' in head:
        return False
    for cut in range(0, 4):
        try:
            head[:len(head) - cut].decode('utf-8')
            return True
        except UnicodeDecodeError:
            continue
    return False


def k_binary_tree_ok(raw):
    return len(raw) >= 12 and int.from_bytes(raw[:4], 'little') == len(raw)


def k_is_readable(raw):
    if raw[:4] in (b'MSES', HS_MAGIC) or raw[:2] == b'PK':
        return True
    return k_readable_text(raw) or k_binary_tree_ok(raw)


def k_open(raw):
    if k_is_readable(raw):
        return raw, None
    k_zdict_refresh()
    pos = raw.find(K_ZMAGIC, 0, 32)
    dec = k_decompress(raw)
    if dec is None:
        return raw, None
    return dec, raw[:pos]


def k_pack_like(data, prefix):
    k_zdict_refresh()
    comp = get_compressor().compress(data)
    if prefix and len(prefix) >= 8 and prefix[:2] == b'\x22\x4a':
        head = bytearray(prefix)
    else:
        head = bytearray(b'\x22\x4a\x00\xef' + b'\x00\x00\x00\x00')
    head[4:8] = len(data).to_bytes(4, 'little')
    return bytes(head) + comp


def decode_text(data):
    raw, prefix = k_open(data)
    for enc in ('utf-8', 'latin-1'):
        try:
            return raw.decode(enc), enc
        except UnicodeDecodeError:
            continue
    return raw.decode('latin-1'), 'latin-1'


def encode_text(text, enc):
    return text.encode(enc)


def copy_from_resources(rel):
    src = res_path(*rel.split('/'))
    dst = work_path(*rel.split('/'))
    if not os.path.isfile(src):
        return None
    key = os.path.normpath(dst)
    if key not in _COPIED:
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(src, dst)
        _COPIED.add(key)
    return dst


def read_readable(path):
    with open(path, 'rb') as f:
        raw = f.read()
    data, prefix = k_open(raw)
    return data, prefix


IMG_NAMES_CACHE = {}


def get_skins():
    folder = getTaskDir()
    out = []
    if os.path.isdir(folder):
        for f in sorted(os.listdir(folder)):
            name, ext = os.path.splitext(f)
            if ext.lower() in IMG_EXTS and name.isdigit() and len(name) == 5 and name not in out:
                out.append(name)
    return out


def get_task_names():
    folder = getTaskDir()
    if not os.path.isdir(folder):
        return []
    return [os.path.splitext(f)[0] for f in os.listdir(folder) if os.path.splitext(f)[1].lower() in IMG_EXTS]


def k_task_skins():
    return [int(s) for s in get_skins()]


def package_name_for(skins):
    if len(skins) == 1:
        return skins[0]
    return f'Mod_{len(skins)}_Skin(s)'


def read_pkg(path):
    with open(path, 'rb') as f:
        raw = f.read()
    if raw[:2] != b'PK':
        dec = k_decompress(raw)
        if dec is not None and dec[:2] == b'PK':
            raw = dec
    entries = []
    with zipfile.ZipFile(BytesIO(raw)) as z:
        for info in z.infolist():
            if info.is_dir():
                entries.append([info.filename, None])
            else:
                entries.append([info.filename, z.read(info)])
    return entries


def write_pkg(path, entries):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    buf = BytesIO()
    with zipfile.ZipFile(buf, 'w', compression=zipfile.ZIP_STORED) as z:
        for name, data in entries:
            if data is None:
                z.writestr(name if name.endswith('/') else name + '/', b'')
            else:
                z.writestr(name, data)
    with open(path, 'wb') as f:
        f.write(buf.getvalue())


HERO_ENTRY_RX = re.compile(r'(?:^|/)(\d{3})_([^/]+)/')
SKILL_ENTRY_RX = re.compile(r'(?:^|/)(\d{3})_([^/]+)/skill/[^/]+\.(?:xml|bytes)$', re.I)


def hero_folder_from_entries(entries, hero):
    for name, _ in entries:
        m = HERO_ENTRY_RX.search(name)
        if m and m.group(1) == hero:
            return f'{m.group(1)}_{m.group(2)}'
    return None


def process_root(root, skinpos, copyright_text):
    remove_index = 0
    lobby_scale_text = ''

    for index, child in enumerate(root):
        if child.tag == 'LobbyScale':
            remove_index = index
            lobby_scale_text = (child.text or '')
        else:
            if child.tag == 'SkinPrefab':
                break

    if remove_index > 0 and remove_index < len(root):
        root.remove(root[remove_index])
        for index, child in enumerate(root):
            if index > remove_index and child.tag == 'LobbyScale':
                child.text = lobby_scale_text

    attributes = {'Var': 'Array', 'Type': 'System.String[]'}

    parent_node = None
    for child in root:
        if child.tag == 'copyright':
            parent_node = child
            break

    if parent_node is None:
        parent_node = ET.Element('copyright', attributes)

    social_links = [
        ('Github', 'https://github.com/Kieranwallace-design'),
        ('Discord', 'https://discord.gg/hBuFGEu8uv'),
        ('Youtube', 'https://www.youtube.com/@horizon_nt4r'),
        ('Author', 'MODS_BY_YUKI_2077')
    ]

    for index, child in enumerate(root):
        if child.tag == 'ActorName':
            if not (child.text or '').endswith('_R4NT'):
                child.text = (child.text or '') + '_R4NT'

            if not any(c.tag == 'Item' for c in parent_node):
                ET.SubElement(parent_node, 'Item', child.attrib).text = copyright_text

            for subtag, subvalue in social_links:
                if not any(c.tag == subtag for c in parent_node):
                    ET.SubElement(parent_node, subtag, child.attrib).text = subvalue

            if parent_node not in root:
                root.insert(index + 1, parent_node)
            break
    return root

def clean_empty_directories(base_dir):
    for root_dir, dirs, files in os.walk(base_dir, topdown=False):
        for directory in dirs:
            dir_path = os.path.join(root_dir, directory)
            try:
                if not os.listdir(dir_path):
                    os.rmdir(dir_path)
            except Exception:
                pass

def byteint(num):
    return num.to_bytes(4, byteorder='little')

def bytestr(stri):
    outbyte = byteint(len(stri) + 4)
    outbyte += stri.encode()
    return outbyte

def byteattr(key, attr):
    if key == 'Var':
        if attr[key] == 'Array':
            stri = 'JTArr'
        elif attr[key] == 'String':
            stri = 'JTPri'
        else:
            stri = 'JT' + attr[key]
        aid = 6
    elif key == 'Var_Raw':
        stri = attr[key]
        aid = 6
    elif key == 'Type':
        stri = 'Type' + attr[key]
        aid = 8
    elif key == 'Type_Raw':
        stri = attr[key]
        aid = 8
    else:
        stri = attr[key]
        aid = int(key) if key.isdigit() else 0

    stripro = stri.encode()
    outbyte = byteint(len(stripro) + 8) + byteint(aid) + stripro
    return outbyte

def bytenode(node):
    iftex = False
    name1 = 'Element' if node.tag == 'Item' else node.tag
    name = bytestr(name1)
    attr1 = b''
    aindex = len(node.attrib)
    plus = 8

    for key in node.attrib:
        attr1 += byteattr(key, node.attrib)

    if node.text and (node.text.strip() or (node.text == ' ' and len(node) == 0)):
        stri1 = node.text.strip()
        iftex = True
        stripro = ('V' + stri1).encode()
        attr1 += byteint(len(stripro) + 8) + byteint(5) + stripro + byteint(4)
        aindex += 1
        plus = 4

    attr1 = byteint(len(attr1) + plus) + byteint(aindex) + attr1 + byteint(4)
    alchild = b''

    if len(node):
        cindex = 0
        for child in node:
            alchild += bytenode(child)
            cindex += 1
        alchild = byteint(len(alchild) + 8) + byteint(cindex) + alchild
    else:
        if not iftex:
            alchild = byteint(4)

    bnode = name + attr1 + alchild
    bnode = byteint(len(bnode) + 4) + bnode
    return bnode

def bytes_to_xml_root(data: bytes):
    with BytesIO(data) as byt:
        def read_int() -> int:
            return int.from_bytes(byt.read(4), 'little')

        def read_string(pos: Optional[int] = None) -> str:
            if pos is not None:
                byt.seek(pos)
            length = read_int()
            return byt.read(length - 4).decode()

        def check_four_byte_marker() -> None:
            if read_int() != 4:
                byt.seek(-4, os.SEEK_CUR)

        def parse_attribute(pos: Optional[int] = None) -> Union[str, Dict[str, str]]:
            pos = byt.tell() if pos is None else pos
            byt.seek(pos)
            attr_length = read_int()
            attr_type = read_int()
            data = byt.read(attr_length - 8).decode()

            if attr_type == 5:
                check_four_byte_marker()
                byt.seek(pos + attr_length)
                return data[1:]
            elif attr_type == 6:
                name = 'Var'
                if data.startswith('JT'):
                    data = {
                        'JTArr': 'Array',
                        'JTPri': 'String'
                    }.get(data, data[2:])
            elif attr_type == 8:
                name = 'Type' if data.startswith('Type') else 'Type_Raw'
                data = data[4:] if name == 'Type' else data
            else:
                name = str(attr_type)

            byt.seek(pos + attr_length)
            return {name: data}

        def parse_node(parent_id: Optional[int] = None, start_pos: Optional[int] = None) -> int:
            nonlocal node_id
            start_pos = byt.tell() if start_pos is None else start_pos
            byt.seek(start_pos)
            node_length = read_int()
            node_name = read_string()
            node_name = 'Item' if node_name == 'Element' else node_name

            current_id = node_id
            node_id += 1

            byt.seek(4, os.SEEK_CUR)
            attr_count = read_int()

            attributes = {}
            text_content = None

            for _ in range(attr_count):
                attr = parse_attribute()
                if isinstance(attr, str):
                    text_content = attr
                else:
                    attributes.update(attr)

            element = ET.SubElement(
                root if parent_id is None else nodes[parent_id],
                node_name,
                attrib=attributes
            )
            nodes[current_id] = element

            if text_content is not None:
                element.text = ' ' if text_content == '' else text_content

            check_four_byte_marker()

            remaining_bytes = start_pos + node_length - byt.tell()
            if remaining_bytes > 12:
                byt.seek(4, os.SEEK_CUR)
                child_count = read_int()
                for _ in range(child_count):
                    parse_node(current_id, byt.tell())

            byt.seek(start_pos + node_length)
            return current_id

        node_id = 0
        nodes = {}

        root_length = read_int()
        root_name = read_string()
        root_name = 'Item' if root_name == 'Element' else root_name

        byt.seek(4, os.SEEK_CUR)
        root_attr_count = read_int()

        root_attrs = {}
        root_text = None

        for _ in range(root_attr_count):
            attr = parse_attribute()
            if isinstance(attr, str):
                root_text = attr
            else:
                root_attrs.update(attr)

        root = ET.Element(root_name, attrib=root_attrs)
        if root_text is not None:
            root.text = root_text

        check_four_byte_marker()

        remaining_bytes = root_length - byt.tell()
        if remaining_bytes > 12:
            byt.seek(4, os.SEEK_CUR)
            child_count = read_int()
            for _ in range(child_count):
                parse_node(None, byt.tell())

    return root

def replace_items(source_parent, target_parent, source_tag, target_tag):
    source = source_parent.find(source_tag)
    target = target_parent.find(target_tag)
    if source is None or target is None:
        return
    new_items = [item.text for item in source.findall("Item") if item.text and item.text.strip()]
    for item in list(target):
        target.remove(item)
    for val in new_items:
        ET.SubElement(target, "Item", Var="String", Type="System.String").text = val

def replace_camera(source_parent, target_parent, source_tag, target_tag):
    source = source_parent.find(source_tag)
    target = target_parent.find(target_tag)
    if source is not None and target is not None and source.text:
        target.text = source.text

def replace_node_by_tag_after(source_parent, target_parent, source_tag, after_tag):
    source_node = source_parent.find(source_tag)
    if source_node is None:
        return
    children = list(target_parent)
    for i, child in enumerate(children):
        if child.tag == after_tag:
            for j in range(i+1, len(children)):
                if children[j].tag == source_tag:
                    children[j].text = source_node.text
                    return

def copy_node_before(root, skin_item, node_name, before_node_name):
    source_node = skin_item.find(node_name)
    if source_node is None:
        return
    for existing in root.findall(node_name):
        root.remove(existing)
    target_parent = root
    before_node = root.find(before_node_name)
    if before_node is None:
        return
    new_node = ET.Element(source_node.tag, source_node.attrib)
    new_node.text = source_node.text
    index = list(target_parent).index(before_node)
    target_parent.insert(index, new_node)

def indent(elem, level=0):
    i = "\n" + level*"   "
    if len(elem):
        if not elem.text or not elem.text.strip():
            elem.text = i + "   "
        for child in elem:
            indent(child, level+1)
        if not elem.tail or not elem.tail.strip():
            child.tail = i
    if level and (not elem.tail or not elem.tail.strip()):
        elem.tail = i

def update_lobby_show(root, show_path, camera_path):
    showLOD_node = root.find(".//ArtSkinLobbyShowLOD")
    if showLOD_node is not None:
        for item in list(showLOD_node):
            showLOD_node.remove(item)
        ET.SubElement(showLOD_node, "Item", Var="String", Type="System.String").text = show_path
    idleLOD_node = root.find(".//ArtSkinLobbyIdleShowLOD")
    if idleLOD_node is not None:
        for item in list(idleLOD_node):
            idleLOD_node.remove(item)
        for _ in range(3):
            ET.SubElement(idleLOD_node, "Item", Var="String", Type="System.String").text = " "
    camera_node = root.find(".//ArtSkinLobbyShowCamera")
    if camera_node is not None:
        camera_node.text = camera_path

def remove_light_nodes_near_run_speed(root):
    for run_speed in root.findall(".//runAnimationBaseSpeed"):
        parent = None
        for p in root.iter():
            if run_speed in list(p):
                parent = p
                break
        if parent is None:
            continue
        for tag in ["bUnityLight"]:
            node = parent.find(tag)
            if node is not None:
                parent.remove(node)

def auto_copy_string_nodes_before_skinprefab(root, skin_item):
    skinprefab = root.find(".//SkinPrefab")
    if skinprefab is None:
        return

    parent = root
    insert_index = list(parent).index(skinprefab)

    has_ori = root.find(".//oriSkinUseNewMecanim") is not None

    for node in list(skin_item):

        if node.attrib.get("Var") != "String":
            continue

        if not node.text or not node.text.strip():
            continue

        if has_ori and node.tag == "useNewMecanim":
            continue

        for exist in root.findall(node.tag):
            parent.remove(exist)

        new_node = ET.Element(node.tag, node.attrib)
        new_node.text = node.text

        parent.insert(insert_index, new_node)
        insert_index += 1

def convert_skin_id(img):
    if len(img) >= 2 and img[-2:] == "01":
        skin_id = str(int(img[:-2] + img[-1]) + 1)
    else:
        skin_id = str(int(img) + 1)
    return skin_id

HOK_TAG_REMOVE_SKINS = {
    "11601", "11602", "11603", "11604", "11605", "11606", "11607", "11608",
    "11610", "11611", "11613", "11614", "11616", "11618", "11619", "11620",
    "11621", "11622",
}
HOK_TAGS_TO_REMOVE = ("isHokSkin", "hasHokCameraAnim", "useStateDrivenMecanim")


def remove_hok_tags(root):
    removed = 0
    for parent in list(root.iter()):
        for child in list(parent):
            if child.tag in HOK_TAGS_TO_REMOVE:
                parent.remove(child)
                removed += 1
    return removed


def xml_pretty(root):
    return minidom.parseString(ET.tostring(root)).toprettyxml(indent="   ")


def k_add_credit_if_actor(root):
    if root.find('ActorName') is not None:
        try:
            process_root(root, None, "COPYRIGHT R4NT. ALL RIGHTS RESERVED")
        except Exception:
            pass


HERO_NAMES = {}
ACTIONS_REL = 'Ages/Prefab_Characters/Prefab_Hero/Actor_{h}_Actions.pkg.bytes'
COMMON_REL = 'Ages/Prefab_Characters/Prefab_Hero/CommonActions.pkg.bytes'
SKIN_XML_EXTRA = {
    '10611': [('ee9b9808-b5c8-45f4-8b1c-ad09fefd5b62', 'ee9b9808-b5c8-45f4-8b1c-ad09fefd5b64')],
}
SKIP_SKINS = {"13215", }
SPECIAL_EFFECT_PATH = {"16707": "Prefab_Skill_Effects/Component_Effects/16707/16707_5", }
SPECIAL_JIASU_MAP = {"53806": "Iggy_sprint_HD", "15009": "T2_Spint", "19908": "EF_19908_Li_sprint_loop", "19016": "ZhuGeLiang_sprint_01_7s", "52414": "52414_Capheny_sprint_loop",}

SKIP_HASTE_E1 = {"0000", "0001",}

SKIP_HASTE_E1_LEAVE = {"53806", "19016",}
ICON_KEYS = (b"Skin_Icon_BackToTown", b"Skin_Icon_Animation",)
track_template = """    <Track trackName="SKINID_HasteE1_FX" eventType="TriggerParticle" guid="412ea073-5944-46e4-ae5e-3037e855fda7" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
      <Event eventName="TriggerParticle" time="0.000" length="5.000" isDuration="true" guid="81cc2363-5270-4ebf-8d63-ee953436ade7">
        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />
        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/HERONAME/SKINID/jiasu_tongyong_01.prefab" refParamName="" useRefParam="false" />
        <Vector3 name="bindPosOffset" x="0.000" y="0.700" z="-0.600" refParamName="" useRefParam="false" />
      </Event>
      <SkinOrAvatarList id="HEROID"/>
    </Track>
"""

track_template_leave = """    <Track trackName="SKINID_HasteE1L_FX" eventType="TriggerParticle" guid="412ea073-5944-46e4-ae5e-3037e855fda7" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
      <Event eventName="TriggerParticle" time="0.000" length="5.000" isDuration="true" guid="33d560cb-4b84-4eaa-a851-e57d7a7de1c7">
        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />
        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/HERONAME/SKINID/jiasu_tongyong_01" refParamName="" useRefParam="false" />
        <Vector3 name="bindPosOffset" x="0.000" y="0.700" z="-0.600" refParamName="" useRefParam="false" />
      </Event>
      <SkinOrAvatarList id="HEROID"/>
    </Track>
"""
replacements = [
    {
        "pattern": r'<Track trackName="19908_huijidi_01".*?</Track>\s*<Track trackName="19908_huicheng_tongyong_01".*?</Track>',

        "replacement": r'''<Track trackName="19908_huijidi_01" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="10" guid="29633672-e4f4-4822-9ccf-8f8a0d673f12" status="false" />
      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">
        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/199_Li/19908/huijidi_01.prefab" refParamName="" useRefParam="true"/>
      </Event>
      <SkinOrAvatarList id="19900"/>
    </Track>
    <Track trackName="19908_huicheng_tongyong_01" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="10" guid="29633672-e4f4-4822-9ccf-8f8a0d673f12" status="false" />
      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">
        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/199_Li/19908/huicheng_tongyong_01.prefab" refParamName="" useRefParam="true"/>
        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>
      </Event>
      <SkinOrAvatarList id="19900"/>
    </Track>
    <Track trackName="19908_huijidi_02" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="10" guid="29633672-e4f4-4822-9ccf-8f8a0d673f12" status="true" />
      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">
        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/199_Li/19908/huijidi_02.prefab" refParamName="" useRefParam="true"/>
      </Event>
      <SkinOrAvatarList id="19900"/>
    </Track>
    <Track trackName="19908_huicheng_tongyong_02" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="10" guid="29633672-e4f4-4822-9ccf-8f8a0d673f12" status="true" />
      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">
        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/199_Li/19908/huicheng_tongyong_02.prefab" refParamName="" useRefParam="true"/>
        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>
      </Event>
      <SkinOrAvatarList id="19900"/>
    </Track>'''
    },
    {
        "pattern": r'<Track trackName="15412_huijidi_01".*?</Track>\s*<Track trackName="15412_huicheng_tongyong_01".*?</Track>',

        "replacement": r'''<Track trackName="15412_huijidi_01" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="3" guid="54bef446-7cce-4539-97a8-9a0cbd37563d" status="true"/>
      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">
        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/154_HuaMuLan/15412/huijidi_01.prefab" refParamName="" useRefParam="true"/>
      </Event>
      <SkinOrAvatarList id="15400"/>
    </Track>
    <Track trackName="15412_huicheng_tongyong_01" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="3" guid="54bef446-7cce-4539-97a8-9a0cbd37563d" status="true"/>
      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">
        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/154_HuaMuLan/15412/huicheng_tongyong_01.prefab" refParamName="" useRefParam="true"/>
        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>
      </Event>
      <SkinOrAvatarList id="15400"/>
    </Track>
    <Track trackName="15412_personality_01" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="3" guid="54bef446-7cce-4539-97a8-9a0cbd37563d" status="true"/>
      <Event eventName="TriggerParticle" time="0.000" length="8.333" isDuration="true" guid="08b0db5c-b086-4656-abf8-3a80aebaddf2">
        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/154_HuaMuLan/15412/Huicheng_ personality_01.prefab" refParamName="" useRefParam="true"/>
        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>
        <Vector3i name="scalingInt" x="10000" y="10000" z="10000" refParamName="" useRefParam="false"/>
      </Event>
      <SkinOrAvatarList id="15400"/>
    </Track>
    <Track trackName="15412_huijidi_01_r" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="3" guid="54bef446-7cce-4539-97a8-9a0cbd37563d" status="false"/>
      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">
        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/154_HuaMuLan/15412/huijidi_01_r.prefab" refParamName="" useRefParam="true"/>
      </Event>
      <SkinOrAvatarList id="15400"/>
    </Track>
    <Track trackName="15412_huicheng_tongyong_01_r" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="3" guid="54bef446-7cce-4539-97a8-9a0cbd37563d" status="false"/>
      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">
        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/154_HuaMuLan/15412/huicheng_tongyong_01_r.prefab" refParamName="" useRefParam="true"/>
        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>
      </Event>
      <SkinOrAvatarList id="15400"/>
    </Track>
    <Track trackName="15412_personality_01_r" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="3" guid="54bef446-7cce-4539-97a8-9a0cbd37563d" status="false"/>
      <Event eventName="TriggerParticle" time="0.000" length="8.333" isDuration="true" guid="08b0db5c-b086-4656-abf8-3a80aebaddf2">
        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/154_HuaMuLan/15412/Huicheng_ personality_01_r.prefab" refParamName="" useRefParam="true"/>
        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>
        <Vector3i name="scalingInt" x="10000" y="10000" z="10000" refParamName="" useRefParam="false"/>
      </Event>
      <SkinOrAvatarList id="15400"/>
    </Track>'''
    },
    {
        "pattern": r'<Track trackName="53806_HasteE1_FX".*?</Track>',

        "replacement": r'''<Track trackName="53806_Iggy_sprint_start" eventType="TriggerParticle" guid="412ea073-5944-46e4-ae5e-3037e855fda7" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
      <Event eventName="TriggerParticle" time="0.000" length="1.250" isDuration="true" guid="33d560cb-4b84-4eaa-a851-e57d7a7de1c7">
        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />
        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/538_Iggy/53806/Iggy_sprint_start" refParamName="" useRefParam="false" />
      </Event>
      <SkinOrAvatarList id="53800"/>
    </Track>
    <Track trackName="53806_Iggy_sprint" eventType="TriggerParticle" guid="412ea073-5944-46e4-ae5e-3037e855fda7" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
      <Event eventName="TriggerParticle" time="1.250" length="3.000" isDuration="true" guid="33d560cb-4b84-4eaa-a851-e57d7a7de1c7">
        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />
        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/538_Iggy/53806/Iggy_sprint_HD" refParamName="" useRefParam="false" />
      </Event>
      <SkinOrAvatarList id="53800"/>
    </Track>
    <Track trackName="53806_Iggy_sprint_end" eventType="TriggerParticle" guid="412ea073-5944-46e4-ae5e-3037e855fda7" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
      <Event eventName="TriggerParticle" time="4.000" length="5.000" isDuration="true" guid="33d560cb-4b84-4eaa-a851-e57d7a7de1c7">
        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />
        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false" />
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/538_Iggy/53806/Iggy_sprint_end" refParamName="" useRefParam="false" />
      </Event>
      <SkinOrAvatarList id="53800"/>
    </Track>'''
    },
    {
        "pattern": r'<Track trackName="11620_huijidi_01".*?</Track>\s*<Track trackName="11620_huicheng_tongyong_01".*?</Track>',

        "replacement": r'''<Track trackName="11620_huijidi_01" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">
        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false" />
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />
        <String name="parentResourceName" value="" refParamName="" useRefParam="false" />
        <String name="resourceName" value="prefab_skill_effects/component_effects/11620/11620_5_3/huijidi_01" refParamName="" useRefParam="true" />
      </Event>
      <SkinOrAvatarList id="11600"/>
    </Track>
    <Track trackName="11620_huicheng_tongyong_01" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">
        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />
        <String name="parentResourceName" value="" refParamName="" useRefParam="false" />
        <String name="resourceName" value="prefab_skill_effects/component_effects/11620/11620_5_3/huicheng_tongyong_01" refParamName="" useRefParam="true" />
        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false" />
      </Event>
      <SkinOrAvatarList id="11600"/>
    </Track>
    <Track trackName="11620_PlayAnimDuration" eventType="PlayAnimDuration" guid="d35930a9-97ab-40fb-ad8a-909a1bd34a6e" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">
    <Event eventName="PlayAnimDuration" time="0.000" length="7.000" isDuration="true" guid="1a41ab72-56d1-491a-9817-c34ff85a7c30">
    <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>
    <String name="clipName" value="11620/Awaken/Home" refParamName="" useRefParam="false"/>
    <int name="layer" value="5" refParamName="" useRefParam="false"/>
    <bool name="bLoop" value="true" refParamName="" useRefParam="false"/>
    <float name="crossFadeTime" value="0.100" refParamName="" useRefParam="false"/>
    <bool name="alwaysAnimate" value="true" refParamName="" useRefParam="false"/>
    </Event>
    <SkinOrAvatarList id="11600"/>
    </Track>
    <Track trackName="11620_PlayAnimDuration" eventType="PlayAnimDuration" guid="42b8cbc8-586c-4c90-931e-6bfc7d88885d" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">
    <Event eventName="PlayAnimDuration" time="7.000" length="1.500" isDuration="true" guid="7479f531-128b-4ca2-aebc-0d3ab7ffc7b1">
    <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false"/>
    <String name="clipName" value="11620/Awaken/Gohome" refParamName="" useRefParam="false"/>
    <int name="layer" value="5" refParamName="" useRefParam="false"/>
    <bool name="alwaysAnimate" value="true" refParamName="" useRefParam="false"/>
    </Event>
    <SkinOrAvatarList id="11600"/>
    </Track>
    <Track trackName="PlayAnimDuration0" eventType="PlayAnimDuration" guid="b370cde0-135a-4674-9c66-ff9dd825b5e5" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">
      <Event eventName="PlayAnimDuration" time="9.000" length="1.000" isDuration="true">
        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />
        <String name="clipName" value="11620/Awaken/Dance16_Sprint" refParamName="" useRefParam="false" />
        <int name="layer" value="5" refParamName="" useRefParam="false" />
        <bool name="alwaysAnimate" value="true" refParamName="" useRefParam="false" />
      </Event>
      <SkinOrAvatarList id="11600" />
    </Track>
    <Track trackName="PlayAnimDuration0" eventType="PlayAnimDuration" guid="b370cde0-135a-4674-9c66-ff9dd825b5e5" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">
      <Event eventName="PlayAnimDuration" time="9.000" length="1.000" isDuration="true">
        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />
        <String name="clipName" value="11620/Awaken/Dance16_Sprint_Idle" refParamName="" useRefParam="false" />
        <int name="layer" value="5" refParamName="" useRefParam="false" />
        <bool name="alwaysAnimate" value="true" refParamName="" useRefParam="false" />
      </Event>
      <SkinOrAvatarList id="11600" />
    </Track>
    <Track trackName="PlayAnimDuration0" eventType="PlayAnimDuration" guid="b370cde0-135a-4674-9c66-ff9dd825b5e5" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">
      <Event eventName="PlayAnimDuration" time="9.000" length="1.000" isDuration="true">
        <TemplateObject name="targetId" objectName="self" id="0" isTemp="false" refParamName="" useRefParam="false" />
        <String name="clipName" value="11620/Awaken/Dance16_Sprint_end" refParamName="" useRefParam="false" />
        <int name="layer" value="5" refParamName="" useRefParam="false" />
        <bool name="alwaysAnimate" value="true" refParamName="" useRefParam="false" />
      </Event>
      <SkinOrAvatarList id="11600" />
    </Track>'''
    },
    {
        "pattern": r'<Track trackName="11620_HasteE1_FX".*?</Track>',

        "replacement": r'''<Track trackName="ChangeAnimDuration0" eventType="ChangeAnimDuration" guid="ea003467-1765-42ab-b54c-a0bcf1f591ce" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">
      <Event eventName="ChangeAnimDuration" time="0.000" length="5.000" isDuration="true">
        <TemplateObject name="targetId" objectName="target" id="1" isTemp="false" refParamName="" useRefParam="false" />
        <String name="originalAnimName" value="Run" refParamName="" useRefParam="false" />
        <String name="changedAnimName" value="11620/Awaken/Dance16_Sprint" refParamName="" useRefParam="false" />
        <bool name="bDontChangeIfNotExist" value="true" refParamName="" useRefParam="false" />
        <bool name="bChangeRunAnimBaseSpeed" value="true" refParamName="" useRefParam="false" />
        <float name="runAnimBaseSpeed" value="0.700" refParamName="" useRefParam="false" />
      </Event>
      <SkinOrAvatarList id="11600" />
    </Track>
    <Track trackName="ChangeAnimDuration0" eventType="ChangeAnimDuration" guid="236535a1-e044-430b-b91d-906fe6ad9f80" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">
      <Event eventName="ChangeAnimDuration" time="0.000" length="5.000" isDuration="true">
        <TemplateObject name="targetId" objectName="target" id="1" isTemp="false" refParamName="" useRefParam="false" />
        <String name="originalAnimName" value="Idle" refParamName="" useRefParam="false" />
        <String name="changedAnimName" value="11620/Awaken/Dance16_Sprint_Idle" refParamName="" useRefParam="false" />
        <bool name="bDontChangeIfNotExist" value="true" refParamName="" useRefParam="false" />
        <bool name="bChangeRunAnimBaseSpeed" value="true" refParamName="" useRefParam="false" />
        <float name="runAnimBaseSpeed" value="0.700" refParamName="" useRefParam="false" />
      </Event>
      <SkinOrAvatarList id="11600" />
    </Track>'''
    },
    {
        "pattern": r'<Track trackName="13314_HasteE1_FX".*?</Track>',

        "replacement": r'''<Track trackName="13314_EF_13314_DiRenJie_sprint_start" eventType="TriggerParticle" guid="412ea073-5944-46e4-ae5e-3037e855fda7" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
      <Event eventName="TriggerParticle" time="0.000" length="1.000" isDuration="true" guid="33d560cb-4b84-4eaa-a851-e57d7a7de1c7">
        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/133_DiRenJie/13314/EF_13314_DiRenJie_sprint_start" refParamName="" useRefParam="false"/>
      </Event>
      <SkinOrAvatarList id="13300"/>
    </Track>
    <Track trackName="13314_EF_13314_DiRenJie_sprint" eventType="TriggerParticle" guid="412ea073-5944-46e4-ae5e-3037e855fda7" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
      <Event eventName="TriggerParticle" time="1.000" length="3.500" isDuration="true" guid="33d560cb-4b84-4eaa-a851-e57d7a7de1c7">
        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/133_DiRenJie/13314/EF_13314_DiRenJie_sprint_loop" refParamName="" useRefParam="false"/>
      </Event>
      <SkinOrAvatarList id="13300"/>
    </Track>
    <Track trackName="13314_EF_13314_DiRenJie_sprint_end" eventType="TriggerParticle" guid="412ea073-5944-46e4-ae5e-3037e855fda7" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
      <Event eventName="TriggerParticle" time="4.000" length="5.000" isDuration="true" guid="33d560cb-4b84-4eaa-a851-e57d7a7de1c7">
        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/133_DiRenJie/13314/EF_13314_DiRenJie_sprint_end" refParamName="" useRefParam="false"/>
      </Event>
      <SkinOrAvatarList id="13300"/>
    </Track>'''
    },
    {
        "pattern": r'<Track trackName="51015_huijidi_01".*?</Track>\s*<Track trackName="51015_huicheng_tongyong_01".*?</Track>',

        "replacement": r'''<Track trackName="51015_huijidi_01" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="39" guid="f0265a9e-6e5b-4d95-b3bd-7d932a05882b" status="false"/>
      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">
        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/510_Liliana/51015/huijidi_01.prefab" refParamName="" useRefParam="true"/>
      </Event>
      <SkinOrAvatarList id="51000"/>
    </Track>
    <Track trackName="51015_huicheng_tongyong_01" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="39" guid="f0265a9e-6e5b-4d95-b3bd-7d932a05882b" status="false"/>
      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">
        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/510_Liliana/51015/huicheng_tongyong_01.prefab" refParamName="" useRefParam="true"/>
        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>
      </Event>
      <SkinOrAvatarList id="51000"/>
    </Track>
    <Track trackName="51015_huijidi_02" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="39" guid="f0265a9e-6e5b-4d95-b3bd-7d932a05882b" status="true"/>
      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">
        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/510_Liliana/51015/huijidi_02.prefab" refParamName="" useRefParam="true"/>
      </Event>
      <SkinOrAvatarList id="51000"/>
    </Track>
    <Track trackName="51015_huicheng_tongyong_02" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="39" guid="f0265a9e-6e5b-4d95-b3bd-7d932a05882b" status="true"/>
      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">
        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/510_Liliana/51015/huicheng_tongyong_02.prefab" refParamName="" useRefParam="true"/>
        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>
      </Event>
      <SkinOrAvatarList id="51000"/>
    </Track>'''
    },
    {
        "pattern": r'<Track trackName="17106_huijidi_01".*?</Track>\s*<Track trackName="17106_huicheng_tongyong_01".*?</Track>',

        "replacement": r'''    <Track trackName="CheckSkillCombineConditionDuration0" eventType="CheckSkillCombineConditionDuration" guid="b267c617-2f19-487c-b272-7cee49e7c2aa" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">
     <Event eventName="CheckSkillCombineConditionDuration" time="0.000" length="7.000" isDuration="true" guid="a86fc380-f146-4338-ab9d-9089461c7a43">
     <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />
     <int name="skillCombineId" value="171900" refParamName="" useRefParam="false" />
     <Enum name="checkOPType" value="3" refParamName="" useRefParam="false" />
     <int name="skillCombineLevel" value="1" refParamName="" useRefParam="false" />
     </Event>
     </Track>
     <Track trackName="TriggerParticle0" eventType="TriggerParticle" guid="8d7d44fd-62fa-4b58-b473-9f603053239d" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
     <Condition id="0" guid="b267c617-2f19-487c-b272-7cee49e7c2aa" status="true" />
     <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="bef7397c-8c43-4ebf-8430-e2fade278da6">
     <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />
     <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />
     <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/171_ZhangFei/17106/ZhangFei_Huicheng_tongyong_02_Bone_Gu03.prefab" refParamName="" useRefParam="false" />
     <String name="bindPointName" value="Bone_Gu03" refParamName="" useRefParam="false" />
     </Event>
     <SkinOrAvatarList id="17100"/>
     </Track>
     <Track trackName="TriggerParticle0" eventType="TriggerParticle" guid="63ea4315-cf17-43d1-8b83-663b4792168a" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
     <Condition id="0" guid="b267c617-2f19-487c-b272-7cee49e7c2aa" status="true" />
     <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="62f2d14c-c209-441b-9087-c530e192af14">
     <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />
     <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />
     <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/171_ZhangFei/17106/ZhangFei_Huicheng_tongyong_01.prefab" refParamName="" useRefParam="false" />
     </Event>
     <SkinOrAvatarList id="17100"/>
     </Track>
     <Track trackName="TriggerParticleTick1" eventType="TriggerParticleTick" guid="2c65e287-794f-41ea-80cc-d234b0ca3c4b" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
     <Condition id="0" guid="b267c617-2f19-487c-b272-7cee49e7c2aa" status="true" />
     <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="96e2c4e7-52aa-4a63-81a8-9c06ad366695">
     <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />
     <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />
     <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/171_ZhangFei/17106/ZhangFei_huijidi_01.prefab" refParamName="" useRefParam="false" />
     </Event>
     <SkinOrAvatarList id="17100"/>
     </Track>
     <Track trackName="TriggerParticle0" eventType="TriggerParticle" guid="9952cb48-8cb1-453d-8cf4-f4b0d943d083" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
     <Condition id="0" guid="b267c617-2f19-487c-b272-7cee49e7c2aa" status="false" />
     <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="0e3b89ab-f496-403b-bf75-c9896288c843">
     <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />
     <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />
     <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/171_ZhangFei/17106/ZhangFei_Huicheng_tongyong_02.prefab" refParamName="" useRefParam="false" />
     </Event>
     <SkinOrAvatarList id="17100"/>
     </Track>
     <Track trackName="TriggerParticleTick1" eventType="TriggerParticleTick" guid="00f24da1-d7ae-45b4-906d-d29ef1ab0fba" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
     <Condition id="0" guid="b267c617-2f19-487c-b272-7cee49e7c2aa" status="false" />
     <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="56378a64-90b5-47d9-9fb1-86c10a2b0432">
     <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />
     <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />
     <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/171_ZhangFei/17106/ZhangFei_huijidi_02.prefab" refParamName="" useRefParam="false" />
     </Event>
     <SkinOrAvatarList id="17100"/>
     </Track>'''
    },
    {
        "pattern": r'<Track trackName="15217_huijidi_01".*?</Track>\s*<Track trackName="15217_huicheng_tongyong_01".*?</Track>',

        "replacement": r'''<Track trackName="15217_huijidi_01" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="10" guid="0cd08efb-40aa-426c-a00a-14bb61956df9" status="false" />
      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">
        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/152_WangZhaoJun/15217/huijidi_01.prefab" refParamName="" useRefParam="true"/>
      </Event>
      <SkinOrAvatarList id="15200"/>
    </Track>
    <Track trackName="15217_huicheng_tongyong_01" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="10" guid="0cd08efb-40aa-426c-a00a-14bb61956df9" status="false" />
      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">
        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/152_WangZhaoJun/15217/huicheng_tongyong_01.prefab" refParamName="" useRefParam="true"/>
        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>
      </Event>
      <SkinOrAvatarList id="15200"/>
    </Track>
    <Track trackName="15217_huijidi_02" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="10" guid="0cd08efb-40aa-426c-a00a-14bb61956df9" status="true" />
      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">
        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/152_WangZhaoJun/15217/huijidi_02.prefab" refParamName="" useRefParam="true"/>
      </Event>
      <SkinOrAvatarList id="15200"/>
    </Track>
    <Track trackName="15217_huicheng_tongyong_02" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="10" guid="0cd08efb-40aa-426c-a00a-14bb61956df9" status="true" />
      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">
        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/152_WangZhaoJun/15217/huicheng_tongyong_02.prefab" refParamName="" useRefParam="true"/>
        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>
      </Event>
      <SkinOrAvatarList id="15200"/>
    </Track>'''
    },
    {
        "pattern": r'<Track trackName="15009_HasteE1_FX".*?</Track>',
        "replacement": r'''<Track trackName="15009" eventType="TriggerParticle" guid="412ea073-5944-46e4-ae5e-3037e855fda7" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
      <Event eventName="TriggerParticle" time="0.000" length="5.000" isDuration="true" guid="33d560cb-4b84-4eaa-a851-e57d7a7de1c7">
        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/150_HanXin/15009/T2_Spint.prefab" refParamName="" useRefParam="false"/>
      </Event>
      <SkinOrAvatarList id="15000"/>
    </Track>'''
    },

    {
        "pattern": r'<Track trackName="15009_HasteE1L_FX".*?</Track>',
        "replacement": r'''<Track trackName="15009" eventType="TriggerParticle" guid="412ea073-5944-46e4-ae5e-3037e855fda7" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
      <Event eventName="TriggerParticle" time="0.000" length="5.000" isDuration="true" guid="33d560cb-4b84-4eaa-a851-e57d7a7de1c7">
        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/150_HanXin/15009/T2_Spint.prefab" refParamName="" useRefParam="false"/>
      </Event>
      <SkinOrAvatarList id="15000"/>
    </Track>'''
     },
    {
        "pattern": r'<Track trackName="16707_HasteE1_FX".*?</Track>',
        "replacement": r'''<Track trackName="16707_HasteE1_FX" eventType="TriggerParticle" guid="412ea073-5944-46e4-ae5e-3037e855fda7" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
      <Event eventName="TriggerParticle" time="0.000" length="5.000" isDuration="true" guid="33d560cb-4b84-4eaa-a851-e57d7a7de1c7">
        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="Prefab_Skill_Effects/Component_Effects/16707/16707_5/wukong_sprint_loop.prefab" refParamName="" useRefParam="false"/>
      </Event>
      <SkinOrAvatarList id="16700"/>
    </Track>'''
    },

    {
        "pattern": r'<Track trackName="16707_HasteE1L_FX".*?</Track>',
        "replacement": r'''<Track trackName="16707_HasteE1L_FX" eventType="TriggerParticle" guid="412ea073-5944-46e4-ae5e-3037e855fda7" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
      <Event eventName="TriggerParticle" time="0.000" length="5.000" isDuration="true" guid="33d560cb-4b84-4eaa-a851-e57d7a7de1c7">
        <TemplateObject name="targetId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="1" objectName="target" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="Prefab_Skill_Effects/Component_Effects/16707/16707_5/wukong_sprint" refParamName="" useRefParam="false"/>
      </Event>
      <SkinOrAvatarList id="16700"/>
    </Track>
    <Track trackName="SetAnimationParamsTick0" eventType="SetAnimationParamsTick" guid="878b1915-aa54-4182-a0bf-01021a093066" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
      <Event eventName="SetAnimationParamsTick" time="0.000" length="5.000" isDuration="true" guid="58114e55-f3b1-41d9-a34c-c105bd8abe1f">
        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />
        <Array name="intNames" refParamName="" useRefParam="false" type="String">
          <String value="Art_AwakenLevel" />
        </Array>
        <Array name="intValues" refParamName="" useRefParam="false" type="int">
          <int value="1" />
        </Array>
      </Event>
      <SkinOrAvatarList id="16700"/>
    </Track>'''
    },
    {
        "pattern": r'<Track trackName="17108_huijidi_01".*?</Track>\s*<Track trackName="17108_huicheng_tongyong_01".*?</Track>',

        "replacement": r'''<Track trackName="17108_huijidi_01" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="10" guid="e7f7f5f5-db0d-43e3-8fbd-5ec3253ccf5c" status="false" />
      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">
        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/171_zhangfei/17108/huijidi_01.prefab" refParamName="" useRefParam="true"/>
      </Event>
      <SkinOrAvatarList id="17100"/>
    </Track>
    <Track trackName="17108_huicheng_tongyong_01" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="10" guid="e7f7f5f5-db0d-43e3-8fbd-5ec3253ccf5c" status="false" />
      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">
        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/171_zhangfei/17108/huicheng_tongyong_01.prefab" refParamName="" useRefParam="true"/>
        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>
      </Event>
      <SkinOrAvatarList id="17100"/>
    </Track>
    <Track trackName="17108_huijidi_02" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="10" guid="e7f7f5f5-db0d-43e3-8fbd-5ec3253ccf5c" status="true" />
      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">
        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/171_zhangfei/17108/EF_17108_zhangfei_huijidi_02.prefab" refParamName="" useRefParam="true"/>
      </Event>
      <SkinOrAvatarList id="17100"/>
    </Track>
    <Track trackName="17108_huicheng_tongyong_02" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="10" guid="e7f7f5f5-db0d-43e3-8fbd-5ec3253ccf5c" status="true" />
      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">
        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/171_zhangfei/17108/EF_17108_zhangfei_Huicheng_02.prefab" refParamName="" useRefParam="true"/>
        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>
      </Event>
      <SkinOrAvatarList id="17100"/>
    </Track>'''
    },
    {
        "pattern": r'<Track trackName="59501_huijidi_01".*?</Track>\s*<Track trackName="59501_huicheng_tongyong_01".*?</Track>',

        "replacement": r'''<Track trackName="人" eventType="CheckSkillCombineConditionTick" guid="8afaa2a1-e2fa-4360-a46b-8232b9b3b1bb" enabled="true" useRefParam="false" refParamName="" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">
      <Event eventName="CheckSkillCombineConditionTick" time="0.000" isDuration="false" guid="4a18918b-2110-4aeb-ad3f-6f0cfd5c8cbd">
        <TemplateObject name="targetId" objectName="target" id="1" isTemp="false" refParamName="" useRefParam="false" />
        <int name="skillCombineId" value="595425" refParamName="" useRefParam="false" />
        <Enum name="checkOPType" value="5" EnumValue="大等于" refParamName="" useRefParam="false" />
        <int name="skillCombineLevel" value="1" refParamName="" useRefParam="false" />
      </Event>
      <SkinOrAvatarList id="59500" />
    </Track>
    <Track trackName="光" eventType="CheckSkillCombineConditionTick" guid="d0e8dc95-ddbc-405f-819e-8b98e84a1978" enabled="true" useRefParam="false" refParamName="" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">
      <Event eventName="CheckSkillCombineConditionTick" time="0.000" isDuration="false" guid="6a6f2867-7188-48a9-be48-f77f0e3be6ca">
        <TemplateObject name="targetId" objectName="target" id="1" isTemp="false" refParamName="" useRefParam="false" />
        <int name="skillCombineId" value="595415" refParamName="" useRefParam="false" />
        <Enum name="checkOPType" value="5" EnumValue="大等于" refParamName="" useRefParam="false" />
        <int name="skillCombineLevel" value="1" refParamName="" useRefParam="false" />
      </Event>
      <SkinOrAvatarList id="59500" />
    </Track>
    <Track trackName="暗" eventType="CheckSkillCombineConditionTick" guid="52ab280d-eed6-41b8-8df3-27f7d3a8bdc0" enabled="true" useRefParam="false" refParamName="" execOnForceStopped="false" execOnActionCompleted="false" SkinAvatarFilterType="9">
      <Event eventName="CheckSkillCombineConditionTick" time="0.000" isDuration="false" guid="ab21875d-2801-4ba2-94d7-c3713b8fa92d">
        <TemplateObject name="targetId" objectName="target" id="1" isTemp="false" refParamName="" useRefParam="false" />
        <int name="skillCombineId" value="595425" refParamName="" useRefParam="false" />
        <Enum name="checkOPType" value="5" EnumValue="大等于" refParamName="" useRefParam="false" />
        <int name="skillCombineLevel" value="1" refParamName="" useRefParam="false" />
      </Event>
      <SkinOrAvatarList id="59500" />
    </Track>
    <Track trackName="59501_huijidi_01" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="10" guid="8afaa2a1-e2fa-4360-a46b-8232b9b3b1bb" status="false" />
        <Condition id="10" guid="d0e8dc95-ddbc-405f-819e-8b98e84a1978" status="false" />
      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">
        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/595_LiXin/59501/huijidi_01.prefab" refParamName="" useRefParam="true"/>
      </Event>
      <SkinOrAvatarList id="59500"/>
    </Track>
    <Track trackName="59501_huicheng_tongyong_01" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="10" guid="8afaa2a1-e2fa-4360-a46b-8232b9b3b1bb" status="false" />
        <Condition id="10" guid="d0e8dc95-ddbc-405f-819e-8b98e84a1978" status="false" />
      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">
        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/595_LiXin/59501/huicheng_tongyong_01.prefab" refParamName="" useRefParam="true"/>
        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>
      </Event>
      <SkinOrAvatarList id="59500"/>
    </Track>
    <Track trackName="59501_huijidi_02" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="10" guid="d0e8dc95-ddbc-405f-819e-8b98e84a1978" status="true" />
      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">
        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/595_LiXin/59501/huijidi_02.prefab" refParamName="" useRefParam="true"/>
      </Event>
      <SkinOrAvatarList id="59500"/>
    </Track>
    <Track trackName="59501_huicheng_tongyong_02" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="10" guid="d0e8dc95-ddbc-405f-819e-8b98e84a1978" status="true" />
      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">
        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/595_LiXin/59501/huicheng_tongyong_02.prefab" refParamName="" useRefParam="true"/>
        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>
      </Event>
      <SkinOrAvatarList id="59500"/>
    </Track>
    <Track trackName="59501_huijidi_03" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="10" guid="52ab280d-eed6-41b8-8df3-27f7d3a8bdc0" status="true" />
      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">
        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/595_LiXin/59501/huijidi_03.prefab" refParamName="" useRefParam="true"/>
      </Event>
      <SkinOrAvatarList id="59500"/>
    </Track>
    <Track trackName="59501_huicheng_tongyong_03" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
    	<Condition id="10" guid="52ab280d-eed6-41b8-8df3-27f7d3a8bdc0" status="true" />
      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">
        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false"/>
        <String name="parentResourceName" value="" refParamName="" useRefParam="false"/>
        <String name="resourceName" value="prefab_skill_effects/hero_skill_effects/595_LiXin/59501/huicheng_tongyong_03.prefab" refParamName="" useRefParam="true"/>
        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false"/>
      </Event>
      <SkinOrAvatarList id="59500"/>
    </Track>'''
    },
]


def hero_name_for(hero):
    if hero in HERO_NAMES:
        return HERO_NAMES[hero]
    path = work_path(*ACTIONS_REL.format(h=hero).split('/'))
    if not os.path.isfile(path):
        path = res_path(*ACTIONS_REL.format(h=hero).split('/'))
    if os.path.isfile(path):
        try:
            folder = hero_folder_from_entries(read_pkg(path), hero)
            if folder:
                HERO_NAMES[hero] = folder.split('_', 1)[1]
                return HERO_NAMES[hero]
        except Exception:
            return None
    return None


SKILL_TEXT_PAIRS = [
    (
        '<String name="sound_pairs" value="prefab_skill_effects/hero_skill_effects/{hero_folder}/{skin_id}/{folder_name}_spell01_bullet_01" refParamName="" useRefParam="false" />',
        '''<String name="resourceName" value="prefab_skill_effects/hero_skill_effects/{hero_folder}/{skin_id}/{folder_name}_attack_spell01a" refParamName="" useRefParam="false" />
        <String name="resourceName2" value="prefab_skill_effects/hero_skill_effects/{hero_folder}/{skin_id}/{folder_name}_attack_spell01g" refParamName="" useRefParam="false" />
        <String name="resourceName3" value="prefab_skill_effects/hero_skill_effects/{hero_folder}/{skin_id}/{folder_name}_attack_spell01h" refParamName="" useRefParam="false" />''',
    ),
]


def fill_template(template, skin_id, folder):
    return (template
            .replace('{hero_folder}', folder)
            .replace('{folder_name}', folder.split('_', 1)[1])
            .replace('{skin_id}', skin_id))


def skill_patch_text(text, skin_id, folder):
    prefix = skin_id[:3]
    hero_name = folder.split('_', 1)[1]
    base = prefix + '00'
    patterns = [
        (r'"bAllowEmptyEffect" value="true"', '"bAllowEmptyEffect" value="false"'),
        (rf"(?i)prefab_skill_effects/hero_skill_effects/{re.escape(prefix + '_' + hero_name)}(?!/{skin_id}|/\d{{5}}/)",
         f"prefab_skill_effects/hero_skill_effects/{prefix}_{hero_name}/{skin_id}"),
        (rf'"skinId" value="{skin_id}"', f'"skinId" value="{base}"'),
    ]
    for find_pattern, replace_pattern in patterns:
        text = re.sub(find_pattern, lambda m, r=replace_pattern: r, text, flags=re.I)
    for old, new in SKIN_XML_EXTRA.get(skin_id, []):
        text = text.replace(old, new)
    for old_t, new_t in SKILL_TEXT_PAIRS:
        text = text.replace(fill_template(old_t, skin_id, folder), fill_template(new_t, skin_id, folder))
    return text


def holiday_create_track(prefab_path, prefab_file, condition_lines, enabled_value, use_ref_value, event_guid):
    track_normal = f'''  <Track trackName="GetHolidayResourcePathTick" eventType="GetHolidayResourcePathTick" guid="9347312c-777f-d0dd-1146-f1f7db8b1330" enabled="{enabled_value}" useRefParam="{use_ref_value}" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true">
    <Event eventName="GetHolidayResourcePathTick" time="0.000" isDuration="false" guid="{event_guid}">
      <String name="holidayResourcePathPrefix" value="{prefab_path}.prefab" refParamName="" useRefParam="false" />
      <String name="outPathParamName" value="{prefab_file}" refParamName="" useRefParam="false" />
      <String name="outSoundEventParamName" value="" refParamName="" useRefParam="false" />
    </Event>
  </Track>'''
    if condition_lines:
        track_normal = track_normal.replace('<Event eventName="GetHolidayResourcePathTick"', '\n    '.join(condition_lines) + '\n    <Event eventName="GetHolidayResourcePathTick"', 1)
    return track_normal


def holiday_convert(xml):
    head = ''
    m = re.match(r'^(\ufeff?)\s*(<\?xml[^>]*\?>)\s*', xml, flags=re.I)
    if m:
        head = m.group(2) + '\n'
        xml = xml[m.end():]
    lines = xml.splitlines()
    modified = False
    i = 0
    processed_paths = set()
    while i < len(lines):
        line = lines[i]
        name_type = "resourceName"
        if '<String name="prefabName"' in line:
            name_type = "prefabName"
        elif '<String name="prefab"' in line:
            name_type = "prefab"
        if ('<String name="resourceName"' in line or '<String name="prefabName"' in line or '<String name="prefab"' in line) and 'useRefParam="false"' in line and 'value="' in line:
            event_start, event_end = find_event_bounds(lines, i)
            event_guid = extract_event_guid(lines[event_start])
            track_start, track_end = find_track_bounds(lines, event_start, event_end)
            if track_start is None:
                i += 1
                continue
            track_line = lines[track_start]
            enabled_match = re.search(r'enabled="([^"]+)"', track_line)
            use_ref_match = re.search(r'useRefParam="([^"]+)"', track_line)
            enabled_value = enabled_match.group(1) if enabled_match else "true"
            use_ref_value = use_ref_match.group(1) if use_ref_match else "false"
            condition_lines = extract_conditions(lines, track_start, track_end)
            value_start = line.find('value="') + len('value="')
            value_end = line.find('"', value_start)
            prefab_path = line[value_start:value_end]
            if not (prefab_path.startswith("prefab_skill_effects/hero_skill_effects/") or prefab_path.startswith("Prefab_Skill_Effects/Hero_Skill_Effects/") or prefab_path.startswith("Prefab_Skill_Effects/Component_Effects/")):
                i += 1
                continue
            prefab_file = os.path.basename(prefab_path).lower()
            lines[i] = f'          <String name="{name_type}" value="" refParamName="{prefab_file}" useRefParam="true" />'
            key = (prefab_file.lower(), enabled_value, use_ref_value)
            if key not in processed_paths:
                track_text = holiday_create_track(prefab_path, prefab_file, condition_lines, enabled_value, use_ref_value, event_guid)
                lines.insert(track_start, track_text)
                processed_paths.add(key)
            modified = True
            i += 1
        i += 1
    if not modified:
        return None
    return head + '\n'.join(lines)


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
    return event_start, event_end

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
    return track_start, track_end

def extract_conditions(lines, track_start, track_end):
    if track_start is None or track_end is None: return []
    return [line.strip() for line in lines[track_start:track_end+1] if line.strip().startswith('<Condition ')]

def extract_event_guid(line):
    match = re.search(r'guid="([^"]+)"', line)
    return match.group(1) if match else "e259b449-5d23-617b-63a5-147eb474e3f3"


def stage_ages(skins):
    keys = list(skins)
    for skin in progress(keys, 'Ages  '):
        hero = skin[:3]
        rel = ACTIONS_REL.format(h=hero)
        work = work_path(*rel.split('/'))
        src = work if os.path.isfile(work) else res_path(*rel.split('/'))
        if not os.path.isfile(src):
            tqdm.write(f'{saturn_tag("WARN   ", colors.YELLOW)} {colors.DARK_GRAY}Not found {colors.YELLOW}>> {rel}{colors.RESET}')
            continue
        try:
            entries = read_pkg(src)
        except Exception as e:
            tqdm.write(f'{saturn_tag("ERROR  ", colors.RED)} {colors.DARK_GRAY}Cannot open {colors.RED}>> {rel} ({e}){colors.RESET}')
            continue
        folder = hero_folder_from_entries(entries, hero)
        if folder is None:
            tqdm.write(f'{saturn_tag("WARN   ", colors.YELLOW)} {colors.DARK_GRAY}Hero folder not found {colors.YELLOW}>> {rel}{colors.RESET}')
            continue
        HERO_NAMES[hero] = folder.split('_', 1)[1]
        changed = False
        for item in entries:
            name, data = item
            m = SKILL_ENTRY_RX.search(name)
            if data is None or not m or m.group(1) != hero:
                continue
            text, enc = decode_text(data)
            new = skill_patch_text(text, skin, folder)
            conv = holiday_convert(new)
            if conv is not None:
                new = conv
            if new != text:
                item[1] = encode_text(new, enc)
                changed = True
        if changed:
            write_pkg(work, entries)
            mark_edited(work)


_HEROSKIN_CACHE = {}


def heroskin_data():
    if 'data' not in _HEROSKIN_CACHE:
        path = res_path('Databin', 'Client', 'Actor', 'heroSkin.bytes')
        data = None
        if os.path.isfile(path):
            data, _ = read_readable(path)
        _HEROSKIN_CACHE['data'] = data
    return _HEROSKIN_CACHE['data']


def resskin_data():
    if 'res' not in _HEROSKIN_CACHE:
        path = res_path('Databin', 'Client', 'Huanhua', 'ResSkinExclusiveBattleEffectCfg.bytes')
        data = None
        if os.path.isfile(path):
            data, _ = read_readable(path)
        _HEROSKIN_CACHE['res'] = data
    return _HEROSKIN_CACHE['res']


def skinid_to_bytes(skinid):
    return struct.pack("<I", int(skinid))


def skin_has_icons(skinid, icon_keys):
    data = heroskin_data()
    if not data:
        return False
    skin_id_bytes = skinid_to_bytes(skinid)
    offset = 0x8C
    while offset + 6 < len(data):
        length = int.from_bytes(data[offset:offset + 4], "little")
        if length <= 0 or offset + length > len(data):
            offset += 1
            continue
        block = data[offset:offset + length]
        if skin_id_bytes in block and any(icon in block for icon in icon_keys):
            return True
        offset += length
    return False


def skin_exists_in_res_skin(skinid):
    data = resskin_data()
    if not data:
        return False
    return data.find(skinid_to_bytes(skinid)) != -1


def insert_before_action(text, block, last=False):
    lines = text.splitlines(keepends=True)
    target = -1
    for i, line in enumerate(lines):
        if "</Action>" in line:
            target = i
            if not last:
                break
    if target == -1:
        return None
    lines.insert(target, block if block.endswith('\n') else block + '\n')
    return ''.join(lines)


def back_track_text(skin_id, hero_name, hero_id):
    hero_prefix = hero_id[:3]
    effect_path = SPECIAL_EFFECT_PATH.get(skin_id, f"prefab_skill_effects/hero_skill_effects/{hero_prefix}_{hero_name}/{skin_id}")

    track_template = f"""    <Track trackName="{skin_id}_huijidi_01" eventType="TriggerParticleTick" guid="b9729512-4050-459e-9644-dc609c2a3a1f" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
      <Event eventName="TriggerParticleTick" time="7.000" isDuration="false" guid="f7df0085-7f43-4a62-8d4c-1318238ba3ce">
        <TemplateObject name="targetId" id="-1" objectName="None" isTemp="false" refParamName="" useRefParam="false" />
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />
        <String name="parentResourceName" value="" refParamName="" useRefParam="false" />
        <String name="resourceName" value="{effect_path}/huijidi_01.prefab" refParamName="" useRefParam="true" />
      </Event>
      <SkinOrAvatarList id="{hero_id}"/>
    </Track>
    <Track trackName="{skin_id}_huicheng_tongyong_01" eventType="TriggerParticle" guid="28dbc769-e471-407e-8108-9012ecf910d8" enabled="true" useRefParam="false" refParamName="" r="0.000" g="0.000" b="0.000" execOnForceStopped="false" execOnActionCompleted="false" stopAfterLastEvent="true" SkinAvatarFilterType="9">
      <Event eventName="TriggerParticle" time="0.000" length="7.000" isDuration="true" guid="6057cb60-5062-42e9-a6cd-09c8e9e7eb05">
        <TemplateObject name="targetId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />
        <TemplateObject name="objectSpaceId" id="0" objectName="self" isTemp="false" refParamName="" useRefParam="false" />
        <String name="parentResourceName" value="" refParamName="" useRefParam="false" />
        <String name="resourceName" value="{effect_path}/huicheng_tongyong_01.prefab" refParamName="" useRefParam="true" />
        <Vector3 name="bindPosOffset" x="0.000" y="-0.300" z="0.000" refParamName="" useRefParam="false" />
      </Event>
      <SkinOrAvatarList id="{hero_id}"/>
    </Track>
"""
    return track_template


def haste_track_text(template, skin_id, hero_name, hero_id):
    new_track = template.replace("SKINID", skin_id)
    new_track = new_track.replace("HERONAME", f"{hero_id[:3]}_{hero_name}")
    new_track = new_track.replace("HEROID", hero_id)
    effect_name = SPECIAL_JIASU_MAP.get(skin_id, "jiasu_tongyong_01")
    new_track = new_track.replace("jiasu_tongyong_01", effect_name)
    return new_track


def renumber_conditions(text):
    try:
        raw = text.encode('latin-1')
        root = ET.fromstring(raw)
    except Exception:
        return text
    track_order = {}
    for idx, track in enumerate(root.findall(".//Track")):
        guid = track.get("guid")
        if guid and guid not in track_order:
            track_order[guid] = idx
    for elem in root.iter():
        elem_id = elem.get("id")
        elem_guid = elem.get("guid")
        if elem_id is not None and elem_guid in track_order:
            elem.set("id", str(track_order[elem_guid]))
    buf = BytesIO()
    ElementTree(root).write(buf, encoding="utf-8", xml_declaration=True)
    out = buf.getvalue().decode('latin-1')
    m = re.match(r'^((?:\xef\xbb\xbf)?)\s*(<\?xml[^>]*\?>)', text)
    if m:
        out = m.group(1) + m.group(2) + out[out.find('?>') + 2:]
    else:
        out = out[out.find('?>') + 2:].lstrip('\r\n')
    return out


def find_pkg_entry(entries, suffix):
    for item in entries:
        if item[0].lower().endswith(suffix) and item[1] is not None:
            return item
    return None


def stage_common(skins):
    src = work_path(*COMMON_REL.split('/'))
    if not os.path.isfile(src):
        src = res_path(*COMMON_REL.split('/'))
    if not os.path.isfile(src):
        saturn_warn('Not found', COMMON_REL)
        return
    entries = read_pkg(src)
    back = find_pkg_entry(entries, 'commonresource/back.xml')
    haste = find_pkg_entry(entries, 'commonresource/hastee1.xml')
    leave = find_pkg_entry(entries, 'commonresource/hastee1_leave.xml')
    dance = find_pkg_entry(entries, 'commonresource/dancebullet.xml')
    redbuff = find_pkg_entry(entries, 'passiveresource/redbuff_slow.xml')
    changed = False
    texts = {}

    def get_text(item):
        if item is None:
            return None
        if id(item) not in texts:
            raw, prefix = k_open(item[1])
            texts[id(item)] = [raw.decode('latin-1'), raw.decode('latin-1')]
        return texts[id(item)]

    for skin in skins:
        hero = skin[:3]
        hero_name = hero_name_for(hero)
        hero_id = hero + '00'
        if hero_name is None:
            continue
        if back is not None and skin not in SKIP_SKINS and skin_has_icons(skin, ICON_KEYS):
            t = get_text(back)
            new = insert_before_action(t[1], back_track_text(skin, hero_name, hero_id))
            if new is not None:
                t[1] = new
        if skin_exists_in_res_skin(skin):
            if haste is not None and skin not in SKIP_HASTE_E1:
                t = get_text(haste)
                new = insert_before_action(t[1], haste_track_text(track_template, skin, hero_name, hero_id))
                if new is not None:
                    t[1] = new
            if leave is not None and skin not in SKIP_HASTE_E1_LEAVE:
                t = get_text(leave)
                new = insert_before_action(t[1], haste_track_text(track_template_leave, skin, hero_name, hero_id))
                if new is not None:
                    t[1] = new
        base = hero + '00'
        if base != skin:
            for item in (dance, redbuff):
                if item is not None:
                    t = get_text(item)
                    t[1] = t[1].replace(skin, base)
    for item in (back, haste, leave):
        if item is not None and id(item) in texts:
            t = texts[id(item)]
            if t[1] != t[0]:
                for rpl in replacements:
                    t[1] = re.sub(rpl["pattern"], rpl["replacement"], t[1], flags=re.DOTALL)
                t[1] = renumber_conditions(t[1])
    for item in (back, haste, leave, dance, redbuff):
        if item is not None and id(item) in texts:
            t = texts[id(item)]
            if t[1] != t[0]:
                item[1] = t[1].encode('latin-1')
                changed = True
    if changed:
        write_pkg(work_path(*COMMON_REL.split('/')), entries)
        mark_edited(work_path(*COMMON_REL.split('/')))


SPECIAL_AW_SKINS = {}
_SKIN_CHOICES = {}
selected_aw_paths = {}
allowed_ima = ["11620", "11120", "54805", "13314", "13213", "12912", "52710", "19016", "19908"]
pairs = [
    ('ArtSkinPrefabLOD', 'ArtPrefabLOD'),
    ('ArtSkinPrefabLODEx', 'ArtPrefabLODEx'),
    ('ArtSkinLobbyShowLOD', 'ArtLobbyShowLOD'),
    ('ArtSkinLobbyIdleShowLOD', 'ArtLobbyIdleShowLOD'),
]
INFOS_REL = 'Prefab_Characters/Actor_{h}_Infos.pkg.bytes'


def k_ask_special(base_id):
    options = list(SPECIAL_AW_SKINS.get(base_id, {}).keys())
    if not options:
        _SKIN_CHOICES[base_id] = ""
        return
    saturn_info(f'AW options for {base_id}')
    for n, name in enumerate(options, 1):
        print(f'{colors.DARK_GRAY}  {n}. {name}{colors.RESET}')
    _SKIN_CHOICES[base_id] = input(f'{colors.LIGHT_GRAY}[{colors.GREEN}PROMPT {colors.LIGHT_GRAY}] {colors.DARK_GRAY}Select : {colors.RESET}').strip()


def select_aw_paths(skins):
    for base_id, config in SPECIAL_AW_SKINS.items():
        if not any(s.startswith(base_id) for s in skins):
            continue
        options = list(config.keys())
        if base_id not in _SKIN_CHOICES:
            k_ask_special(base_id)
        choice = _SKIN_CHOICES.get(base_id, "")
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            selected_aw_paths[base_id] = config[options[int(choice) - 1]]
        else:
            selected_aw_paths[base_id] = None


def assetref_patch(root, skin_id, folder):
    prefix = skin_id[:3]
    hero_name = folder.split('_', 1)[1]
    key = f"prefab_skill_effects/hero_skill_effects/{prefix}_{hero_name}".lower()
    rx = re.compile(rf"(?i)({re.escape(key)})(?=/)(?!/{skin_id}/|/\d{{5}}/)")
    changed = False
    parents = {}
    for p in root.iter():
        for c in p:
            parents[c] = p
    for el in list(root.iter()):
        txt = el.text
        if not txt or key not in txt.lower():
            continue
        new = rx.sub(lambda m: m.group(1) + '/' + skin_id, txt)
        if new == txt:
            continue
        parent = parents.get(el)
        if parent is None:
            continue
        if new in [c.text for c in parent]:
            continue
        clone = ET.Element(el.tag, dict(el.attrib))
        clone.text = new
        parent.insert(list(parent).index(el) + 1, clone)
        changed = True
    return changed


def find_assetref(hero):
    for base in (work_path('AssetRefs', 'Hero'), res_path('AssetRefs', 'Hero')):
        if os.path.isdir(base):
            for f in sorted(os.listdir(base)):
                if f.startswith(hero + '_AssetRef') and f.endswith('.bytes'):
                    return os.path.join(base, f), f
    return None, None


def stage_assetrefs(skins):
    for skin in progress(list(skins), 'AssetRefs '):
        hero = skin[:3]
        src, fname = find_assetref(hero)
        if src is None:
            tqdm.write(f'{saturn_tag("WARN   ", colors.YELLOW)} {colors.DARK_GRAY}Not found {colors.YELLOW}>> AssetRefs/Hero/{hero}_AssetRef.bytes{colors.RESET}')
            continue
        hero_name = hero_name_for(hero)
        if hero_name is None:
            tqdm.write(f'{saturn_tag("WARN   ", colors.YELLOW)} {colors.DARK_GRAY}Hero folder not found {colors.YELLOW}>> {fname}{colors.RESET}')
            continue
        try:
            data, prefix = read_readable(src)
            root = bytes_to_xml_root(data)
        except Exception as e:
            tqdm.write(f'{saturn_tag("ERROR  ", colors.RED)} {colors.DARK_GRAY}Cannot convert {colors.RED}>> {fname} ({e}){colors.RESET}')
            continue
        if assetref_patch(root, skin, f'{hero}_{hero_name}'):
            dst = work_path('AssetRefs', 'Hero', fname)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            with open(dst, 'wb') as f:
                f.write(bytenode(root))
            mark_edited(dst)


def edit_actorinfo(xml_text, entry_name, base, skin_id):
    pattern = r'(<useNewMecanim Var="String" Type="System.Boolean">True</useNewMecanim>)'
    replacement = r'<oriSkinUseNewMecanim Var="String" Type="System.Boolean">True</oriSkinUseNewMecanim>\n\1'
    if '<oriSkinUseNewMecanim' not in xml_text:
        xml_text = re.sub(pattern, replacement, xml_text)

    pattern2 = r'(Prefab_Characters/Prefab_Hero/133_DiRenJie/13312_DiRenJie_AW1)'
    replacement2 = r'Prefab_Characters/Prefab_Hero/133_DiRenJie/Awaken/13312_DiRenJie_04'
    xml_text = re.sub(pattern2, replacement2, xml_text)

    pattern3 = r'(<Item Var="String" Type="System.String">Prefab_Characters/Prefab_Hero/116_JingKe/11621_JingKe_AW1)'

    if base == "11620" and selected_aw_paths.get("11620"):
        replacement3 = selected_aw_paths["11620"]
    else:
        replacement3 = r'<Item Var="String" Type="System.String">Prefab_Characters/Prefab_Hero/116_JingKe/11621_JingKe_AW5'

    xml_text = re.sub(pattern3, replacement3, xml_text)

    pattern12 = r'(<Item Var="String" Type="System.String">Prefab_Characters/Prefab_Hero/520_Veres/5208_Veres)'

    if base == "52007" and selected_aw_paths.get("52007"):
        replacement12 = selected_aw_paths["52007"]
    else:
        replacement12 = r'<Item Var="String" Type="System.String">Prefab_Characters/Prefab_Hero/520_Veres/5208_Veres'

    xml_text = re.sub(pattern12, replacement12, xml_text)

    pattern4 = r'(Prefab_Characters/Prefab_Hero/167_WuKong/1678_SunWuKong_AW1)'
    replacement4 = r'Prefab_Characters/Prefab_Hero/167_WuKong/Awaken/1678_SunWuKong_03'
    xml_text = re.sub(pattern4, replacement4, xml_text)

    pattern5 = r'(<ArtSkinLobbyShowCamera Var="String" Type="System.String">Prefab_Characters/Prefab_Hero/116_JingKe/Awaken/11621_JingKe_AW1_Cam</ArtSkinLobbyShowCamera>)'
    replacement5 = r'<ArtSkinLobbyShowMovie Var="String" Type="System.String">Prefab_Characters/Prefab_Hero/116_JingKe/Awaken/11621_Jingke_Movie</ArtSkinLobbyShowMovie>\n\1'
    xml_text = re.sub(pattern5, replacement5, xml_text)

    pattern6 = r'(<ArtSkinLobbyShowCamera Var="String" Type="System.String">Prefab_Characters/Prefab_Hero/167_WuKong/Awaken/1678_SunWuKong_03_Cam</ArtSkinLobbyShowCamera>)'
    replacement6 = r'<ArtSkinLobbyShowMovie Var="String" Type="System.String">Prefab_Characters/Prefab_Hero/167_WuKong/Awaken/1678_SunWuKong_03_Movie</ArtSkinLobbyShowMovie>\n\1'
    xml_text = re.sub(pattern6, replacement6, xml_text)

    exclude_skins = ["13316", "14120", "15905"]
    if skin_id not in exclude_skins:
        pattern7 = r'\s*<bDisableCameraOnLoaded[^>]*>True</bDisableCameraOnLoaded>'
        xml_text = re.sub(pattern7, '', xml_text)

    pattern8 = r'(<CrossFadeTime Var="String" Type="System.Single">0</CrossFadeTime>)'
    replacement8 = r''
    xml_text = re.sub(pattern8, replacement8, xml_text)

    pattern9 = r'(<useTimeline Var="String" Type="System.Boolean">True</useTimeline>)'
    replacement9 = r''
    xml_text = re.sub(pattern9, replacement9, xml_text)


    exclude_skins = {"15905"}
    if skin_id not in exclude_skins:
        pattern11 = r'</IdleShowConfigs>\s*<bDisableCameraOnLoaded Var="String" Type="System.Boolean">True</bDisableCameraOnLoaded>'
        replacement11 = r'</IdleShowConfigs>'
        xml_text = re.sub(pattern11, replacement11, xml_text)

    pattern13= r'(<Item Var="String" Type="System.String">Prefab_Characters/Prefab_Hero/545_Aim/5455_Aim)'

    if base == "54504" and selected_aw_paths.get("54504"):
        replacement13 = selected_aw_paths["54504"]
    else:
        replacement13 = r'<Item Var="String" Type="System.String">Prefab_Characters/Prefab_Hero/545_Aim/5455_Aim'

    xml_text = re.sub(pattern13, replacement13, xml_text)
    root = ET.fromstring(xml_text)
    skin_item = None
    search_id = base if "_trap_" in entry_name else skin_id
    for item in root.findall(".//Item[@Var='Com'][@Type='Assets.Scripts.GameLogic.SkinElement']"):
        for child in item.iter():
            if child.text and search_id in child.text:
                skin_item = item
                break
        if skin_item is not None:
            break
    if skin_item is not None:
        for source_tag, target_tag in pairs:
            replace_items(skin_item, root, source_tag, target_tag)
            target = root.find(f".//{target_tag}")
            if target is not None:
                for item in target.findall("Item"):
                    value = item.text or ""
                    if target_tag == "ArtPrefabLOD":
                        for i in range(2, 10):
                            value = value.replace(f"_LOD{i}", "_LOD1")
                    elif target_tag == "ArtLobbyIdleShowLOD":
                        for i in range(2, 10):
                            value = value.replace(f"_IdleShow{i}", "_IdleShow1")
                    item.text = value
        if base == "13311":
            update_lobby_show(skin_item,
                "Prefab_Characters/Prefab_Hero/133_DiRenJie/1331_DiRenJie_Cam",
                "Prefab_Characters/Prefab_Hero/133_DiRenJie/Awaken/13312_DiRenJie_AW5_Cam"
            )

        elif base == "11620":
            update_lobby_show(skin_item,
                "Prefab_Characters/Prefab_Hero/116_JingKe/Awaken/11621_JingKe_AW1_Cam",
                "Prefab_Characters/Prefab_Hero/116_JingKe/Awaken/11621_JingKe_AW5_Cam"
            )

        elif base == "16707":
            update_lobby_show(skin_item,
                "Prefab_Characters/Prefab_Hero/167_WuKong/1678_SunWuKong_AW1_Cam",
                "Prefab_Characters/Prefab_Hero/167_WuKong/Awaken/1678_SunWuKong_03_Cam"
            )

        elif base == "19015":
            for elem in root.findall(".//useMecanim"):
                parent = root
                for p in root.iter():
                    if elem in list(p):
                        parent = p
                        break
                parent.remove(elem)

        elif base == "19016":
            for elem in root.findall(".//useMecanim"):
                parent = root
                for p in root.iter():
                    if elem in list(p):
                        parent = p
                        break
                parent.remove(elem)

        elif base == "54805":
            for elem in root.findall(".//useNewMecanim"):
                parent = root
                for p in root.iter():
                    if elem in list(p):
                        parent = p
                        break
                parent.remove(elem)

        elif base == "54211":
            for tag in ("useMecanim", "oriSkinUseNewMecanim", "useNewMecanim"):
                for p in list(root.iter()):
                    for elem in p.findall(tag):
                        p.remove(elem)
        auto_copy_string_nodes_before_skinprefab(root, skin_item)
    remove_light_nodes_near_run_speed(root)
    if base in HOK_TAG_REMOVE_SKINS:
        remove_hok_tags(root)
    indent(root)
    return root


def actorinfo_second_pass(root):
    found_images = [name for name in get_task_names() if name in allowed_ima]
    for img in found_images:
        skin_id = convert_skin_id(img)
        template = None
        for item in root.findall(".//Item[@Type='Assets.Scripts.GameLogic.SkinElement']"):
            block_text = "".join(ET.tostring(item, encoding="unicode"))
            if f"/{skin_id}_" in block_text:
                template = item
                break
        if template is not None:
            for item in root.findall(".//Item[@Type='Assets.Scripts.GameLogic.SkinElement']"):
                if item is not template:
                    attrs = dict(item.attrib)
                    item.clear()
                    item.attrib.update(attrs)
                    for child in template:
                        item.append(child)


def stage_model(skins):
    for skin in progress(list(skins), 'Model '):
        hero = skin[:3]
        rel = INFOS_REL.format(h=hero)
        work = work_path(*rel.split('/'))
        src = work if os.path.isfile(work) else res_path(*rel.split('/'))
        if not os.path.isfile(src):
            tqdm.write(f'{saturn_tag("WARN   ", colors.YELLOW)} {colors.DARK_GRAY}Not found {colors.YELLOW}>> {rel}{colors.RESET}')
            continue
        skin_raw = skin[3:].lstrip('0')
        if not skin_raw:
            continue
        skin_id = f"{hero}{int(skin_raw) + 1}"
        try:
            entries = read_pkg(src)
        except Exception as e:
            tqdm.write(f'{saturn_tag("ERROR  ", colors.RED)} {colors.DARK_GRAY}Cannot open {colors.RED}>> {rel} ({e}){colors.RESET}')
            continue
        changed = False
        for item in entries:
            name, data = item
            if data is None or not name.lower().endswith('_actorinfo.bytes'):
                continue
            m = HERO_ENTRY_RX.search(name)
            if not m or m.group(1) != hero:
                continue
            try:
                raw, prefix = k_open(data)
                root0 = bytes_to_xml_root(raw)
                baseline = bytenode(root0)
                root = edit_actorinfo(xml_pretty(root0), name, skin, skin_id)
                actorinfo_second_pass(root)
                k_add_credit_if_actor(root)
                out = bytenode(root)
            except Exception as e:
                tqdm.write(f'{saturn_tag("ERROR  ", colors.RED)} {colors.DARK_GRAY}Cannot edit {colors.RED}>> {name} ({e}){colors.RESET}')
                continue
            if out != baseline:
                item[1] = out
                changed = True
        if changed:
            write_pkg(work, entries)
            mark_edited(work)


class BaseInfo:
    def __init__(self):
        return

    def skinpos(self, type: object, heroid: int, skinid: int):
        return type(str(heroid)[0:3] + str(int(str(skinid), base=10) % 100 + 1))

    def evopos(self, id: int=None):
        evos = [self.skinpos(int, (s // 100) * 100, s) for s in sorted(list_skins_evo)]
        if id is not None:
            return evos[id]
        return evos

    def GenerateID(self, heroid: int, skinid: int, start: int=1, stop: int=21):
        sp = [str(skinid // 100) + str(i) for i in range(start, stop)]
        sid = [str(heroid // 100) + str(i) if i >= 10 else str(heroid + i) for i in range(start, stop)]
        return sp + sid


class Databin(BaseInfo):
        def __init__(self):
                self.__preset = {
                        'HeroSkin': ('/Actor/heroSkin.bytes', (4, 4, 0, 4, 0, 0, 4, 109, 12, 0, 0, 0, 0, 4,0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0, 0, 2, 2, 99, 99), self.heroskin, 0, None, None),
                        'HeroSkinShop': ('/Shop/HeroSkinShop.bytes', (4, 4, 0, 4, 0, 0, 4, 109, 12, 75, 9, 30), self.heroskinshop, 0, None, None),
                        'BattleBank': ('/Sound/BattleBank.bytes', (4, 0, 4, 4, 4, 4, 6, 0, 6), self.battlebank, 2, (0,1), None),
                        'ChatSound': ('/Sound/ChatSound.bytes', (4, 0, 4, 4, 4, 4, 6, 0, 6), self.chatsound, 2, (0,1), None),
                        'HeroSound': ('/Sound/HeroSound.bytes', (4, 0, 4, 4, 4, 4, 6, 0, 6), self.herosound, 2, (0,1), None),
                        'LobbyBank': ('/Sound/LobbyBank.bytes', (4, 0, 4, 4, 4, 4, 6, 0, 6), self.lobbybank, 2, (0,1), None),
                        'LobbySound': ('/Sound/LobbySound.bytes', (4, 0, 4, 4, 4, 4, 6, 0, 6), self.lobbysound, 2, (0,1), None),
                        'skillmark': ('/Skill/skillmark.bytes', (4, 4, 0, 0, 0, 4, 1, 4, 4, 4, 4, 4, 4, 4, 4, 1, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 29), self.skillmark, 0, None, (0, 3)),
                        'liteBulletCfg': ('/Skill/liteBulletCfg.bytes', (4, 1, 0, 4, 2, 2, 2, 1, 4, 2, 2, 2, 14, 2, 2, 2, 0), self.litebulletcfg, 0, None, (0, 3))
                }
                self.__check = (
                        ['BattleBank', 'ChatSound', 'HeroSound', 'LobbyBank', 'LobbySound'],
                        ['HeroSkin', 'HeroSkinShop', 'skillmark', 'liteBulletCfg']
                )
                self.__background = {11621: 'BG_DaoFengJiNiang_11621/BG_yinyingzhishou_01_platform', 1678: 'BG_wukongjuexing2/BG_wukongjuexing2_Platform'}
                self.__backgroundhead = {
                    }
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
                                if outputrootpath == '' or outputrootpath == rootpath:
                                        self.modify(tmpfilename, tmpset[1], tasklist, tmpset[2], tmpset[3], tmpfilename, tmpset[4], tmpset[5])
                                else:
                                        tmpfilename = '/Databin/Client/' + tmpset[0]
                                        self.modify(rootpath + tmpfilename, tmpset[1], tasklist, tmpset[2], tmpset[3], outputrootpath + tmpfilename, tmpset[4], tmpset[5])
                        else:
                                self.__novoice.append(tmpset[0])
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
                                if modifycot == 0:
                                        return 0
                                dic[heroid] = newlists
                        else:
                                return 0
                else:
                        return 0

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
                                if modifycot == 0:
                                        return 0
                                dic[heroid] = newlists
                        else:
                                return 0
                else:
                        return 0

        def __split(self, string: str, sep: str='/', id: int=None):
            splt = string.split(sep)
            return splt[id] if id is not None else splt

        def evoInfo(self, skinpos, lists):
            fmt = ['_2.', 'jpg']
            struct = (24, 0, 0, 28)
            start, stop = (9, len(lists[9:]) + 8)
            if skinpos in self.__background:
                lists[34] = self.__background[skinpos]
            for i in range(start, stop):
                if type(lists[i]) == str and len(lists[i]) > 0:
                    tmp = self.__split(lists[i], '.')
                    if fmt[1] in tmp:
                        lists[i] = tmp[0] + ''.join(fmt)
                else:
                    if i == stop - 1:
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
            if skinpos == 15413:
                return lists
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
            if task[1] in list_skins_evo and skinpos in self.evopos():
                list1 = self.evoInfo(skinpos, list1)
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
                        if task[1] in list_skins_evo:
                            list1 = self.evoInfoshop(skinpos, list1)
                        dic[task[0]] = [self.PackElement(list1, struct)]
                        dic[task[1]] = [self.PackElement(list2, struct)]
                except KeyError:
                        self.__notier.append(str(task[1]))

        def chatsound(self, dic, struct, task):
                del dic[task[0]]
                newlist=[]
                for lis in dic[task[1]]:
                        list1 = self.UnpackElement(lis, struct)
                        list1[2] = task[0]
                        list1[0] = int(str(task[0]) + str(list1[0])[5:])
                        newlist.append(self.PackElement(list1, struct))
                dic[task[1]] = newlist

        def herosound(self, dic, struct, task):
                del dic[task[0]]
                newlist=[]
                for lis in dic[task[1]]:
                        list1 = self.UnpackElement(lis, struct)
                        list1[2] = task[0]
                        list1[0] = int(str(task[0]) + str(list1[0])[5:])
                        newlist.append(self.PackElement(list1, struct))
                dic[task[1]] = newlist

        def lobbysound(self, dic, struct, task):
                del dic[task[0]]
                newlist=[]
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
                        if len(dic[task[1]]) == 1:
                                self.__novoice.append(task[1])
                        for lis in dic[task[1]]:
                                list1 = self.UnpackElement(lis, struct)
                                list1[2] = task[0]
                                newlist.append(self.PackElement(list1, struct))
                        dic[task[1]] = newlist
                else:
                        return 0

        def lobbybank(self, dic, struct, task):
                if task[2]:
                        del dic[task[0]]
                        newlist = []
                        if len(dic[task[1]]) == 1:
                                self.__novoice.append(task[1])
                        for lis in dic[task[1]]:
                                list1 = self.UnpackElement(lis, struct)
                                list1[2] = task[0]
                                newlist.append(self.PackElement(list1, struct))
                        dic[task[1]] = newlist
                else:
                        return 0


        def __GetInt(self,byt):
                return int.from_bytes(byt, 'little')


        def __GetString(self,byt, start):
                st = start + 4
                ofs = self.__GetInt(byt[start:st])
                start = st + ofs
                strii = byt[st:start - 1].decode()
                return (start, strii)


        def __ByteInt(self,num, cot):
                return num.to_bytes(cot, byteorder='little')


        def __GetString(self,byt, start):
                st = start + 4
                ofs = self.__GetInt(byt[start:st])
                start = st + ofs
                strii = byt[st:start - 1].decode()
                return (start, strii)


        def __ByteInt(self,num, cot):
                return num.to_bytes(cot, byteorder='little')


        def __GetString(self,byt, start):
                st = start + 4
                ofs = self.__GetInt(byt[start:st])
                start = st + ofs
                strii = byt[st:start - 1].decode()
                return (start, strii)


        def __ByteInt(self,num, cot):
                return num.to_bytes(cot, byteorder='little')


        def UnpackElement(self,bin, struct):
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


        def testfunc(self, dic, struct, task):
                self.PackElement(self.UnpackElement(dic[task][0], struct), struct)


        def PackElement(self,lists, struct):
                for i in range(0, len(lists)):
                        if struct[i] == 0:
                                lists[i] = self.__ByteString(lists[i])
                        elif type(lists[i]) == int:
                                lists[i] = self.__ByteInt(lists[i], struct[i])
                con = b''.join(lists)
                return self.__ByteInt(len(con), 4) + con


        def __ByteString(self,stri):
                strii = stri.encode()
                strii = self.__ByteInt(len(strii) + 1, 4) + strii + b'\x00'
                return strii


        def modify(self,filepath, struct, tasklist, func, point, outputpath, ismodify=None, cut=None):
                __checkeffect = False
                for ch in tasklist:
                        if ch[2]:
                                __checkeffect = True
                if __checkeffect is False:
                        return None
                strucount = 0
                optimistruct = []
                if point != 0:
                        for i in range(0, point):
                                if struct[i] == 0:
                                        if strucount != 0:
                                                optimistruct.append(strucount)
                                        optimistruct.append(0)
                                        strucount = 0
                                else:
                                        strucount += struct[i]
                bin = BytesIO(filepath) if isinstance(filepath, (bytes, bytearray)) else open(filepath, 'rb')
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
                                        if i == 0:
                                                idnum += self.__GetInt(conten[idnum:idnum + 4]) + 4
                                        else:
                                                idnum += i
                        if cut==None:
                                skinid1 = self.__GetInt(conten[idnum:idnum + struct[point]])
                        else:
                                skinid1 = int(str(self.__GetInt(conten[idnum:idnum + struct[point]]))[cut[0]:cut[1]])
                        if skinid1 in dic:
                                dic[skinid1].append(ofs + conten)
                        else:
                                dic.update({skinid1: [ofs + conten]})
                bin.close()
                if outputpath == '':
                        outputpath = filepath
                filechange = False
                for task in tasklist:
                        isskinexist = True
                        if ismodify is not None:
                                for i in ismodify:
                                        if task[i] not in dic:
                                                isskinexist = False
                        if isskinexist:
                                result=func(dic, struct, task)
                                if result is None:
                                        filechange = True
                                elif result != 0:
                                        pass
                if filechange:
                        lens=0
                        for key in dic:
                                lens+=len(dic[key])
                                dic[key] = b''.join(dic[key])
                        with (outputpath if isinstance(outputpath, MemOut) else open(outputpath, 'wb')) as f:
                                f.write(
                                        b'MSES\x07\x00\x00\x00' +
                                        self.__ByteInt(header[0], 4) +
                                        self.__ByteInt(lens, 4) +
                                        b'\x61' * 32 +
                                        b'\x00' * 16 +
                                        b'UTF-8' +
                                        b'\x00' * 27 +
                                        header[2] +
                                        b'\x00' * 4 +
                                        b'\x8c' +
                                        b'\x00' * 7 +
                                        b''.join(list(dic.values()))
                                )



class Replace:
    def __init__(self):
        self.__svfx = re.compile(r"(prefab_skill_effects/hero_skill_effects/[^/]+)(?=/)(?!/\d{5}/)", re.I)

    def skilleffect(self, skinid, string):
        if not isinstance(string, str) or not string:
            return None
        result, count = self.__svfx.subn(lambda m: m.group(1) + '/' + str(skinid), string)
        if count > 0 and result != string:
            return result
        return None


def detect_client_dir():
    base = res_path('Databin')
    for name in ('Client', 'Cilnt'):
        if os.path.isdir(os.path.join(base, name)):
            return name
    return 'Client'


DBC = detect_client_dir()
SENIOR_REL_PARTS = ('Databin', DBC, 'Actor', 'ResSkinSeniorLabelCfg.bytes')

SKIN_PATCHES = {
    '11620': {
        'Sound': [
            (b'P-\x00', b'\x00\x00\x00'),
            (b'\x15\xbb\x11', b'P-\x00'),
            (b'\x16\xbb\x11', b'P-\x00'),
        ],
    },
    '13311': {
        'Sound': [
            (b'\xf43\x00', b'\x00\x00\x00'),
            (b'\xa0O\x14', b'\xf43\x00'),
            (b'Play_DiRenJie_Voice_Move_Skin11_AW3\x00\x9fO\x14', b'Play_DiRenJie_Voice_Move_Skin11_AW3\x00\xf43\x00'),
            (b'Play_DiRenJie_TiaoXin_Skin11_AW3\x00\x9fO\x14', b'Play_DiRenJie_TiaoXin_Skin11_AW3\x00\xf43\x00'),
            (b'\x9fO\x14\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x00\x00\x00\x1e\x00\x00\x00Hero_DiRenJie_Skin_1331103_VO', b'\xf43\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x00\x00\x00\x1e\x00\x00\x00Hero_DiRenJie_Skin_1331103_VO'),
            (b'\x9eO\x14\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x00\x00\x00\x1f\x00\x00\x00Hero_DiRenJie_Skin_1331102_SFX', b'\xf43\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x00\x00\x00\x1f\x00\x00\x00Hero_DiRenJie_Skin_1331102_SFX'),
            (b'A\x00\x00\x00\x8c\x07\x02\x00\x19\x00\x00\x00Play_DiRenJie_Voice_Move\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x04\x03\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00', b''),
        ],
        'Skill': [
            (b'\x89\x00\x00\x00\xf43\x00\x00\x00\x08\x00\x00\x00133a1b1\x00\x98:\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03K\x00\x00\x00prefab_skill_effects/hero_skill_effects/133_direnjie/13311/DiRenJie_fly_02\x00\x89\x00\x00\x00\xf53\x00\x00\x00\x08\x00\x00\x00133a2b1\x00\x98:\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03K\x00\x00\x00prefab_skill_effects/hero_skill_effects/133_direnjie/13311/DiRenJie_fly_02\x00\x9b\x00\x00\x00\xf63\x00\x00\x00\x08\x00\x00\x00133a3b1\x00\x98:\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03]\x00\x00\x00prefab_skill_effects/hero_skill_effects/133_direnjie/13311/direnjie_attack01_spell01_hongpai\x00\x9a\x00\x00\x00\xf73\x00\x00\x00\x08\x00\x00\x00133a4b1\x00\x98:\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03\\\x00\x00\x00prefab_skill_effects/hero_skill_effects/133_direnjie/13311/direnjie_attack01_spell01_lanpai\x00\x9c\x00\x00\x00\xf83\x00\x00\x00\x08\x00\x00\x00133a5b1\x00\x98:\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03^\x00\x00\x00prefab_skill_effects/hero_skill_effects/133_direnjie/13311/direnjie_attack01_spell01_huangpai\x00\x9b\x00\x00\x00\xf93\x00\x00\x00\x08\x00\x00\x00133s1b1\x00 N\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03]\x00\x00\x00prefab_skill_effects/hero_skill_effects/133_direnjie/13311/direnjie_attack01_spell01_hongpai\x00\x9c\x00\x00\x00\xfa3\x00\x00\x00\x08\x00\x00\x00133s2b1\x00 N\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03^\x00\x00\x00prefab_skill_effects/hero_skill_effects/133_direnjie/13311/direnjie_attack01_spell01_huangpai\x00', b'\x83\x00\x00\x00\xf43\x00\x00\x00\x08\x00\x00\x00133a1b1\x00\x98:\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03E\x00\x00\x00prefab_skill_effects/component_effects/13311/13311_5/DiRenJie_fly_02\x00\x83\x00\x00\x00\xf53\x00\x00\x00\x08\x00\x00\x00133a2b1\x00\x98:\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03E\x00\x00\x00prefab_skill_effects/component_effects/13311/13311_5/DiRenJie_fly_02\x00\x95\x00\x00\x00\xf63\x00\x00\x00\x08\x00\x00\x00133a3b1\x00\x98:\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03W\x00\x00\x00prefab_skill_effects/component_effects/13311/13311_5/direnjie_attack01_spell01_hongpai\x00\x94\x00\x00\x00\xf73\x00\x00\x00\x08\x00\x00\x00133a4b1\x00\x98:\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03V\x00\x00\x00prefab_skill_effects/component_effects/13311/13311_5/direnjie_attack01_spell01_lanpai\x00\x96\x00\x00\x00\xf83\x00\x00\x00\x08\x00\x00\x00133a5b1\x00\x98:\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03X\x00\x00\x00prefab_skill_effects/component_effects/13311/13311_5/direnjie_attack01_spell01_huangpai\x00\x95\x00\x00\x00\xf93\x00\x00\x00\x08\x00\x00\x00133s1b1\x00 N\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03W\x00\x00\x00prefab_skill_effects/component_effects/13311/13311_5/direnjie_attack01_spell01_hongpai\x00\x96\x00\x00\x00\xfa3\x00\x00\x00\x08\x00\x00\x00133s2b1\x00 N\x00\x00\x00\x00\x00\x00\x01\x00\x00\xb0\x04\xe8\x03\x01\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe8\x03\xe8\x03\xe8\x03X\x00\x00\x00prefab_skill_effects/component_effects/13311/13311_5/direnjie_attack01_spell01_huangpai\x00'),
        ],
        'Actor': [
            (b'\x12\x03\x00\x00\xf43\x00\x00\x85\x00\x00\x00\x14\x00\x00\x00F9B9135D9DECEB62_##\x00\x0b\x00\x00\x00\x14\x00\x00\x0075939F64822D8D0D_##\x00\x07\x00\x00\x00301330\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x00\x00\x00\x00\x10\x00\x00\x00Share_13311.jpg\x00\x10\x00\x00\x00Share_13311.jpg\x00\x10\x00\x00\x00Share_13311.jpg\x00\n\x00\x00\x0013311.jpg\x00\x05\x00\x00\x00\x10\x00\x00\x00Skin_Icon_Model\x00\x14\x00\x00\x00D1188909BCF1A796_##\x00\x10\x00\x00\x00Skin_Icon_Skill\x00\x14\x00\x00\x008771C9DA02F4FEA6_##\x00\x16\x00\x00\x00Skin_Icon_SoundEffect\x00\x14\x00\x00\x008D69A8C30826E8D2_##\x00\x13\x00\x00\x00Skin_Icon_Dialogue\x00\x14\x00\x00\x006740D42BD5B8DAF3_##\x00\x15\x00\x00\x00Skin_Icon_Atmosphere\x00\x14\x00\x00\x002231A8E028E42D2D_##\x00\x15\x00\x00\x00Skin_Icon_BackToTown\x00\x14\x00\x00\x00D74BB3893108A06A_##\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00%\x00\x00\x00BG_Commons_01/BG_Commons_01_Platform\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x01m\n\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0c\x00\x00\x003013311.jpg\x00\x10\x00\x00\x003013311head.jpg\x00\x01\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00', b'\x05\x03\x00\x00\xf43\x00\x00\x85\x00\x00\x00\x14\x00\x00\x00F9B9135D9DECEB62_##\x00\x0b\x00\x00\x00\x14\x00\x00\x0075939F64822D8D0D_##\x00\x07\x00\x00\x00301330\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x00\x00\x00\x00\x12\x00\x00\x00Share_13311_2.jpg\x00\x12\x00\x00\x00Share_13311_2.jpg\x00\x12\x00\x00\x00Share_13311_2.jpg\x00\x0c\x00\x00\x0013311_2.jpg\x00\x05\x00\x00\x00\x10\x00\x00\x00Skin_Icon_Model\x00\x14\x00\x00\x00D1188909BCF1A796_##\x00\x10\x00\x00\x00Skin_Icon_Skill\x00\x14\x00\x00\x008771C9DA02F4FEA6_##\x00\x16\x00\x00\x00Skin_Icon_SoundEffect\x00\x14\x00\x00\x008D69A8C30826E8D2_##\x00\x13\x00\x00\x00Skin_Icon_Dialogue\x00\x14\x00\x00\x006740D42BD5B8DAF3_##\x00\x15\x00\x00\x00Skin_Icon_Atmosphere\x00\x14\x00\x00\x002231A8E028E42D2D_##\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x003\x00\x00\x00BG_DiRenJie_13312_T3/BG_yinyingzhishou_01_platform\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x01x\n\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0e\x00\x00\x003013311_2.jpg\x00\x12\x00\x00\x003013311head_2.jpg\x00\x01\x00\x00\x00\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00'),
            (b'\x13\x03\x00\x00\xff3\x00\x00\x85\x00\x00\x00\x14\x00\x00\x00F9B9135D9DECEB62_##\x00\x00\x00\x00\x00\x14\x00\x00\x0075939F64822D8D0D_##\x00\x08\x00\x00\x003013311\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x00\x00\x00\x00\x10\x00\x00\x00Share_13311.jpg\x00\x10\x00\x00\x00Share_13311.jpg\x00\x10\x00\x00\x00Share_13311.jpg\x00\n\x00\x00\x0013311.jpg\x00\x05\x00\x00\x00\x10\x00\x00\x00Skin_Icon_Model\x00\x14\x00\x00\x00D1188909BCF1A796_##\x00\x10\x00\x00\x00Skin_Icon_Skill\x00\x14\x00\x00\x008771C9DA02F4FEA6_##\x00\x16\x00\x00\x00Skin_Icon_SoundEffect\x00\x14\x00\x00\x008D69A8C30826E8D2_##\x00\x13\x00\x00\x00Skin_Icon_Dialogue\x00\x14\x00\x00\x006740D42BD5B8DAF3_##\x00\x15\x00\x00\x00Skin_Icon_Atmosphere\x00\x14\x00\x00\x002231A8E028E42D2D_##\x00\x15\x00\x00\x00Skin_Icon_BackToTown\x00\x14\x00\x00\x00D74BB3893108A06A_##\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00%\x00\x00\x00BG_Commons_01/BG_Commons_01_Platform\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x01m\n\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0c\x00\x00\x003013311.jpg\x00\x10\x00\x00\x003013311head.jpg\x00\x01\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00', b'\x08\x03\x00\x00\xff3\x00\x00\x85\x00\x00\x00\x14\x00\x00\x00F9B9135D9DECEB62_##\x00\x00\x00\x00\x00\x14\x00\x00\x0075939F64822D8D0D_##\x00\n\x00\x00\x003013311_1\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x00\x00\x00\x00\x12\x00\x00\x00Share_13311_2.jpg\x00\x12\x00\x00\x00Share_13311_2.jpg\x00\x12\x00\x00\x00Share_13311_2.jpg\x00\x0c\x00\x00\x0013311_2.jpg\x00\x05\x00\x00\x00\x10\x00\x00\x00Skin_Icon_Model\x00\x14\x00\x00\x00D1188909BCF1A796_##\x00\x10\x00\x00\x00Skin_Icon_Skill\x00\x14\x00\x00\x008771C9DA02F4FEA6_##\x00\x16\x00\x00\x00Skin_Icon_SoundEffect\x00\x14\x00\x00\x008D69A8C30826E8D2_##\x00\x13\x00\x00\x00Skin_Icon_Dialogue\x00\x14\x00\x00\x006740D42BD5B8DAF3_##\x00\x15\x00\x00\x00Skin_Icon_Atmosphere\x00\x14\x00\x00\x002231A8E028E42D2D_##\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x003\x00\x00\x00BG_DiRenJie_13312_T3/BG_yinyingzhishou_01_platform\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x01x\n\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0e\x00\x00\x003013311_2.jpg\x00\x12\x00\x00\x003013311head_2.jpg\x00\x01\x00\x00\x00\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00'),
        ],
        'Shop': [
            (b'"\x01\x00\x00\xf43\x00\x00\x85\x00\x00\x00\x14\x00\x00\x00D898FD6DC80FD88F_##\x00\x00\x00\x00\x00\x14\x00\x00\x0062C20D284D202339_##\x00\x14\x00\x00\x00105E41477A829A72_##\x00\x01\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x0c\x00\x00\x00EVO1new.png\x00\x00\x00\x14\x00\x00\x0064A20BE482EC7A50_##\x00\x01\x0e\x01\x00\x00\x00\x00\x00\x00\x00\x00\x1b\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01;E\x0f\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0f\x00\x00\x0020220910000000\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00;E\x0f\x00\x01\x01\x00\x00\x06\x05\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x03\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x01\x00\x00\x00\x01\x00\x00\x00', b'"\x01\x00\x00\xf43\x00\x00\x85\x00\x00\x00\x14\x00\x00\x00D898FD6DC80FD88F_##\x00\x00\x00\x00\x00\x14\x00\x00\x0062C20D284D202339_##\x00\x14\x00\x00\x00105E41477A829A72_##\x00\x01\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x0c\x00\x00\x00EVO5new.png\x00\x00\x00\x14\x00\x00\x0064A20BE482EC7A50_##\x00\x01\x0e\x01\x00\x00\x00\x00\x00\x00\x00\x00\x1b\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01;E\x0f\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0f\x00\x00\x0020220910000000\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00;E\x0f\x00\x01\x01\x00\x00\x06\x05\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x03\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x01\x00\x00\x00\x01\x00\x00\x00'),
        ],
    },
    '16707': {
        'Sound': [
            (b'<A\x00', b'\x00\x00\x00'),
            (b'1~\x19', b'<A\x00'),
            (b'0~\x19', b'<A\x00'),
            (b'/~\x19\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x00\x00\x00\x1d\x00\x00\x00Hero_WuKong_Skin_1670703_SFX', b'<A\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x00\x00\x00\x1d\x00\x00\x00Hero_WuKong_Skin_1670703_SFX'),
            (b'<\x00\x00\x00\\\x8c\x02\x00\x14\x00\x00\x00Play_WuKong_VO_Move\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x04\x03\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00', b''),
        ],
        'Actor': [
            (b'W\x03\x00\x00<A\x00\x00\xa7\x00\x00\x00\x14\x00\x00\x00EBC0C74462FF4B6A_##\x00\x07\x00\x00\x00\x14\x00\x00\x00DDB8BB646733B67E_##\x00\x07\x00\x00\x00301670\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x00\x00\x00\x00\x10\x00\x00\x00Share_16707.jpg\x00\x10\x00\x00\x00Share_16707.jpg\x00\x10\x00\x00\x00Share_16707.jpg\x00\n\x00\x00\x0016707.jpg\x00\x08\x00\x00\x00\x10\x00\x00\x00Skin_Icon_Model\x00\x14\x00\x00\x008407CA15068FFAAA_##\x00\x14\x00\x00\x00Skin_Icon_Animation\x00\x14\x00\x00\x00C35E60871AB1288B_##\x00\x15\x00\x00\x00Skin_Icon_Atmosphere\x00\x14\x00\x00\x007CD9214682BAB4D9_##\x00\x15\x00\x00\x00Skin_Icon_BackToTown\x00\x14\x00\x00\x0030F7AD035D47227A_##\x00\x10\x00\x00\x00Skin_Icon_Skill\x00\x14\x00\x00\x00B64FCE08AE9DDFE5_##\x00\x16\x00\x00\x00Skin_Icon_SoundEffect\x00\x14\x00\x00\x0051BF047372097407_##\x00\x13\x00\x00\x00Skin_Icon_Dialogue\x00\x14\x00\x00\x00E51142379BF893FC_##\x00\x14\x00\x00\x00Skin_Icon_HeadFrame\x00\x14\x00\x00\x00B68080AD661210A0_##\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00%\x00\x00\x00BG_Commons_01/BG_Commons_01_Platform\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x01/\t\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0b\x00\x00\x00301677.jpg\x00\x0f\x00\x00\x00301677head.jpg\x00\x01\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00', b'k\x03\x00\x00<A\x00\x00\xa7\x00\x00\x00\x14\x00\x00\x00EBC0C74462FF4B6A_##\x00\x07\x00\x00\x00\x14\x00\x00\x00DDB8BB646733B67E_##\x00\x07\x00\x00\x00301670\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x00\x00\x00\x00\x12\x00\x00\x00Share_16707_2.jpg\x00\x12\x00\x00\x00Share_16707_2.jpg\x00\x12\x00\x00\x00Share_16707_2.jpg\x00\x0c\x00\x00\x0016707_2.jpg\x00\x08\x00\x00\x00\x10\x00\x00\x00Skin_Icon_Model\x00\x14\x00\x00\x008407CA15068FFAAA_##\x00\x14\x00\x00\x00Skin_Icon_Animation\x00\x14\x00\x00\x00C35E60871AB1288B_##\x00\x15\x00\x00\x00Skin_Icon_Atmosphere\x00\x14\x00\x00\x007CD9214682BAB4D9_##\x00\x15\x00\x00\x00Skin_Icon_BackToTown\x00\x14\x00\x00\x0030F7AD035D47227A_##\x00\x10\x00\x00\x00Skin_Icon_Skill\x00\x14\x00\x00\x00B64FCE08AE9DDFE5_##\x00\x16\x00\x00\x00Skin_Icon_SoundEffect\x00\x14\x00\x00\x0051BF047372097407_##\x00\x13\x00\x00\x00Skin_Icon_Dialogue\x00\x14\x00\x00\x00E51142379BF893FC_##\x00\x14\x00\x00\x00Skin_Icon_HeadFrame\x00\x14\x00\x00\x00B68080AD661210A0_##\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00-\x00\x00\x00BG_wukongjuexing2/BG_wukongjuexing2_Platform\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x01/\t\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\r\x00\x00\x00301677_2.jpg\x00\x11\x00\x00\x00301677head_2.jpg\x00\x01\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00'),
            (b'W\x03\x00\x00CA\x00\x00\xa7\x00\x00\x00\x14\x00\x00\x00EBC0C74462FF4B6A_##\x00\x00\x00\x00\x00\x14\x00\x00\x00DDB8BB646733B67E_##\x00\x07\x00\x00\x00301677\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x00\x00\x00\x00\x10\x00\x00\x00Share_16707.jpg\x00\x10\x00\x00\x00Share_16707.jpg\x00\x10\x00\x00\x00Share_16707.jpg\x00\n\x00\x00\x0016707.jpg\x00\x08\x00\x00\x00\x10\x00\x00\x00Skin_Icon_Model\x00\x14\x00\x00\x008407CA15068FFAAA_##\x00\x14\x00\x00\x00Skin_Icon_Animation\x00\x14\x00\x00\x00C35E60871AB1288B_##\x00\x15\x00\x00\x00Skin_Icon_Atmosphere\x00\x14\x00\x00\x007CD9214682BAB4D9_##\x00\x15\x00\x00\x00Skin_Icon_BackToTown\x00\x14\x00\x00\x0030F7AD035D47227A_##\x00\x10\x00\x00\x00Skin_Icon_Skill\x00\x14\x00\x00\x00B64FCE08AE9DDFE5_##\x00\x16\x00\x00\x00Skin_Icon_SoundEffect\x00\x14\x00\x00\x0051BF047372097407_##\x00\x13\x00\x00\x00Skin_Icon_Dialogue\x00\x14\x00\x00\x00E51142379BF893FC_##\x00\x14\x00\x00\x00Skin_Icon_HeadFrame\x00\x14\x00\x00\x00B68080AD661210A0_##\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00%\x00\x00\x00BG_Commons_01/BG_Commons_01_Platform\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x01/\t\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0b\x00\x00\x00301677.jpg\x00\x0f\x00\x00\x00301677head.jpg\x00\x01\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00', b'm\x03\x00\x00CA\x00\x00\xa7\x00\x00\x00\x14\x00\x00\x00EBC0C74462FF4B6A_##\x00\x00\x00\x00\x00\x14\x00\x00\x00DDB8BB646733B67E_##\x00\t\x00\x00\x00301677_2\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x00\x00\x00\x00\x12\x00\x00\x00Share_16707_2.jpg\x00\x12\x00\x00\x00Share_16707_2.jpg\x00\x12\x00\x00\x00Share_16707_2.jpg\x00\x0c\x00\x00\x0016707_2.jpg\x00\x08\x00\x00\x00\x10\x00\x00\x00Skin_Icon_Model\x00\x14\x00\x00\x008407CA15068FFAAA_##\x00\x14\x00\x00\x00Skin_Icon_Animation\x00\x14\x00\x00\x00C35E60871AB1288B_##\x00\x15\x00\x00\x00Skin_Icon_Atmosphere\x00\x14\x00\x00\x007CD9214682BAB4D9_##\x00\x15\x00\x00\x00Skin_Icon_BackToTown\x00\x14\x00\x00\x0030F7AD035D47227A_##\x00\x10\x00\x00\x00Skin_Icon_Skill\x00\x14\x00\x00\x00B64FCE08AE9DDFE5_##\x00\x16\x00\x00\x00Skin_Icon_SoundEffect\x00\x14\x00\x00\x0051BF047372097407_##\x00\x13\x00\x00\x00Skin_Icon_Dialogue\x00\x14\x00\x00\x00E51142379BF893FC_##\x00\x14\x00\x00\x00Skin_Icon_HeadFrame\x00\x14\x00\x00\x00B68080AD661210A0_##\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00-\x00\x00\x00BG_wukongjuexing2/BG_wukongjuexing2_Platform\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\n\x00\x00\x00\n\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x02\x01N\t\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\r\x00\x00\x00301677_2.jpg\x00\x11\x00\x00\x00301677_2head.jpg\x00\x01\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00'),
        ],
        'Shop': [
            (b'"\x01\x00\x00<A\x00\x00\xa7\x00\x00\x00\x14\x00\x00\x000B0B75B334002849_##\x00\x00\x00\x00\x00\x14\x00\x00\x006B7679BBD5264133_##\x00\x14\x00\x00\x00942E74C2AD28AE4C_##\x00\x01\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x0c\x00\x00\x00EVO1new.png\x00\x01\x00\x14\x00\x00\x00F838F00FE58B6359_##\x00\x01\x0e\x01\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01KC\x0f\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0f\x00\x00\x0020210323000000\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00KC\x0f\x00\x01\x01\x00\x00\x06\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x06\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x01\x00\x00\x00\x00\x00\x00\x00', b'"\x01\x00\x00<A\x00\x00\xa7\x00\x00\x00\x14\x00\x00\x000B0B75B334002849_##\x00\x00\x00\x00\x00\x14\x00\x00\x006B7679BBD5264133_##\x00\x14\x00\x00\x00942E74C2AD28AE4C_##\x00\x01\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x0c\x00\x00\x00EVO5new.png\x00\x01\x00\x14\x00\x00\x00F838F00FE58B6359_##\x00\x01\x0e\x01\x00\x00\x00\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01KC\x0f\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x0f\x00\x00\x0020210323000000\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00KC\x0f\x00\x01\x01\x00\x00\x06\x01\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x06\x00\x00\x00\x00\x01\x00\x00\x00\x00\x01\x01\x00\x00\x00\x00\x00\x00\x00'),
        ],
    },
    '52011': {
        'Motion': [
            (b' \xcb\x00\x00\x99\x01', b' \xcb\x00\x00\x9b\x01'),
        ],
    },
}


DB_GROUP = {
    'BattleBank': 'Sound', 'ChatSound': 'Sound', 'HeroSound': 'Sound', 'LobbyBank': 'Sound', 'LobbySound': 'Sound',
    'HeroSkin': 'Actor', 'HeroSkinShop': 'Shop', 'skillmark': 'Skill', 'liteBulletCfg': 'Skill',
}
DB_KEYS = ['BattleBank', 'ChatSound', 'HeroSound', 'LobbyBank', 'LobbySound', 'HeroSkin', 'HeroSkinShop', 'skillmark', 'liteBulletCfg']
DB_ORIG = {}
DB_DATA = {}
_SENIOR_EDITED = False


class MemOut:
    def __init__(self):
        self.buf = BytesIO()

    def __enter__(self):
        return self.buf

    def __exit__(self, *args):
        return False

    def value(self):
        return self.buf.getvalue()


def db_rel(*parts):
    return '/'.join(('Databin', DBC) + tuple(parts))


def db_load(rel):
    if rel in DB_DATA:
        return DB_DATA[rel]
    src = res_path(*rel.split('/'))
    if not os.path.isfile(src):
        return None
    data, prefix = read_readable(src)
    DB_ORIG[rel] = data
    DB_DATA[rel] = data
    return data


def db_set(rel, data):
    DB_DATA[rel] = data


def db_finish():
    for rel, cur in list(DB_DATA.items()):
        if cur == DB_ORIG.get(rel):
            continue
        dst = work_path(*rel.split('/'))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(dst, 'wb') as f:
            f.write(cur)
        mark_edited(dst)
    DB_DATA.clear()
    DB_ORIG.clear()


def patched_dirs(skin):
    dirs = set(SKIN_PATCHES.get(skin, {}).keys())
    if int(skin) in list_skins_evo:
        dirs -= {'Actor', 'Shop'}
    return dirs


class DatabinRunner(Databin):
    def run(self, key, rel, tasks):
        data = db_load(rel)
        if data is None:
            return False
        p = self._Databin__preset[key]
        out = MemOut()
        self.modify(data, p[1], tasks, p[2], p[3], out, p[4], p[5])
        new = out.value()
        if new:
            db_set(rel, new)
        return True

    def rel_of_key(self, key):
        return self._Databin__preset[key][0].strip('/').split('/')


def apply_hex_patches(skin, notes):
    skip = {'Actor', 'Shop'} if int(skin) in list_skins_evo else set()
    for dirname, pair_list in SKIN_PATCHES.get(skin, {}).items():
        if dirname in skip:
            continue
        folder = res_path('Databin', DBC, dirname)
        if not os.path.isdir(folder):
            notes.append(('WARN', 'Not found', db_rel(dirname)))
            continue
        for fname in sorted(os.listdir(folder)):
            if not os.path.isfile(os.path.join(folder, fname)):
                continue
            rel = db_rel(dirname, fname)
            data = db_load(rel)
            if data is None or data[:4] != b'MSES':
                continue
            new = data
            for old, newb in pair_list:
                new = new.replace(old, newb)
            if new != data:
                db_set(rel, new)


def organ_skin_patch(skins, notes):
    rel = db_rel('Actor', 'organSkin.bytes')
    data = db_load(rel)
    if data is None:
        notes.append(('WARN', 'Not found', rel))
        return
    new = data
    for skin in skins:
        value = int(skin)
        base = value // 100 * 100
        if base == value:
            continue
        new = new.replace(struct.pack('<H', value), struct.pack('<H', base))
    if new != data:
        db_set(rel, new)


def motion_patch(skins, notes):
    rel = db_rel('Motion', 'ResSkinMotionBaseCfg.bytes')
    if db_load(rel) is None:
        notes.append(('WARN', 'Not found', rel))
        return
    for skin_id in skins:
        all_ids = [skin_id[:3] + f"{i:02}" for i in range(99)]
        all_patterns = [bytes.fromhex(f"{hex(int(id_str))[2:].zfill(4)[2:4]}{hex(int(id_str))[2:].zfill(4)[0:2]}0000") for id_str in all_ids]
        with BytesIO(DB_DATA[rel]) as file:
            file_start = file.read(140)
            all_codes = []
            while True:
                segment_length = file.read(2)
                if not segment_length or len(segment_length) < 2:
                    break
                segment_length_value = segment_length[0] + segment_length[1] * 256 + 2
                code = segment_length + file.read(segment_length_value - 2)
                if all_patterns[all_ids.index(skin_id)] in code:
                    all_codes.append(code)
                elif all_patterns[0] in code:
                    all_codes.append(code)
        dance_codes = []
        dance_codes_database = []
        dance_codes_mod = []
        for code in all_codes:
            if code[0:2] in [b'6\x00', b'S\x00']:
                dance_codes_database.append(code)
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
                        code_to_replace = code[position + 4: position + 8]
                        code = code.replace(code_to_replace, dance_mod_id, 1)
                        break
                dance_codes[i] = code
        else:
            for i, code in enumerate(dance_codes):
                position_ref = code.find(all_patterns[all_ids.index(skin_id)])
                if position_ref == -1:
                    continue
                dance_mod_id = code[position_ref + 4: position_ref + 8]
                for pattern in all_patterns:
                    position = code.find(pattern)
                    if position != -1:
                        code_to_replace = code[position + 4: position + 8]
                        code = code.replace(code_to_replace, dance_mod_id, 1)
                        break
                dance_codes[i] = code
        content = DB_DATA[rel]
        for i in range(len(dance_codes_mod)):
            content = content.replace(dance_codes_mod[i], dance_codes[i], 1)
        db_set(rel, content)


def senior_step(notes):
    global _SENIOR_EDITED
    _SENIOR_EDITED = False
    if not os.path.isfile(res_path(*SENIOR_REL_PARTS)):
        notes.append(('WARN', 'Not found', '/'.join(SENIOR_REL_PARTS)))
        return
    senior_label_main()


def stage_databin(skins):
    runner = DatabinRunner()
    tasks_all = [(int(s[:3]) * 100, int(s), True) for s in skins]
    steps = DB_KEYS + ['organSkin', 'Motion', 'Patches', 'SeniorLabel']
    notes = []
    for step in progress(steps, 'Databin '):
        try:
            if step in DB_KEYS:
                group = DB_GROUP[step]
                tasks = [t for t in tasks_all if group not in patched_dirs(str(t[1]))]
                if not tasks:
                    continue
                rel = db_rel(*runner.rel_of_key(step))
                if not runner.run(step, rel, tasks):
                    notes.append(('WARN', 'Not found', rel))
            elif step == 'organSkin':
                organ_skin_patch(skins, notes)
            elif step == 'Motion':
                motion_patch(skins, notes)
            elif step == 'Patches':
                for skin in skins:
                    apply_hex_patches(skin, notes)
            elif step == 'SeniorLabel':
                senior_step(notes)
        except Exception as e:
            notes.append(('ERROR', f'{step} failed ({e})', ''))
    db_finish()
    for level, message, path in notes:
        if level == 'ERROR':
            saturn_error(message, path or None)
        else:
            saturn_warn(message, path or None)


_IFIX_CHANGED = {}
_THANOS_EDITED = set()
_THANOS_CHECKED = False


def to_work(p):
    p = str(p)
    root = os.path.normpath(getResourcesDir())
    if os.path.normpath(p).startswith(root):
        rel = os.path.relpath(p, root)
        return Path(work_path(rel))
    return Path(p)


def find_file(name):
    parts_list = [
        ('Thanos',),
        ('Databin', DBC, 'Huanhua'),
        ('Databin', DBC),
        ('Databin',),
    ]
    for parts in parts_list:
        work = Path(work_path(*parts, f'{name}.bytes'))
        if work.exists() and is_edited(str(work)):
            return work
    for parts in parts_list:
        src = Path(res_path(*parts, f'{name}.bytes'))
        if src.exists():
            return src
    return None


FULL_AXIS_HEROES = {123, 152, 166, 520, 524, 543, 545, 595, 596, 598}

SKIN_BUTTON = {
    54309: 60, 10916: 61, 12107: 62, 50613: 63, 15217: 64, 14120: 65,
    15905: 67, 13316: 68, 10618: 69, 53612: 70, 17108: 71, 15016: 72,
    52810: 73, 13707: 74, 19016: 75, 13215: 76, 14215: 77, 59602: 78,
    59703: 79, 59903: 80, 10812: 81, 10917: 82, 54807: 83, 19111: 84,
    12313: 85, 59804: 86, 54211: 87, 13615: 88, 11122: 89, 52016: 90,
    54508: 91, 52417: 92, 59501: 93, 15018: 95, 14111: 1, 15212: 2,
    19906: 3, 11115: 4, 11812: 5, 11614: 6, 11616: 7, 15711: 8,
    19508: 9, 15012: 10, 13116: 11, 13015: 12, 15412: 13, 52011: 14,
    15013: 15, 54307: 16, 15015: 17, 10620: 19, 13118: 20, 51015: 21,
    59702: 22, 19015: 23, 13613: 24, 13314: 25, 11107: 26, 52414: 27,
    59901: 28, 59802: 29, 10915: 30, 15413: 31, 50119: 32, 11620: 33,
    11120: 34, 13706: 35, 10714: 36, 52113: 37, 50120: 38, 54805: 39,
    19109: 40, 17408: 42, 12913: 43, 50108: 44, 11215: 45, 13213: 46,
    15903: 47, 54507: 48, 52415: 49, 52908: 50, 15009: 52, 19908: 53,
    53806: 54, 52809: 55, 59902: 56, 16612: 58, 14214: 59,
    10622: 96, 11123: 97, 59301: 98
}

SKIN_BILL = {
    12910: 1, 13210: 2, 16710: 3, 15212: 4, 11812: 5, 19906: 6,
    11616: 7, 15012: 9, 15711: 10, 19508: 8, 15412: 11, 13015: 12,
    13116: 13, 17517: 14, 52011: 15, 15013: 16, 54307: 17, 15014: 18,
    10620: 19, 15015: 20, 13118: 21, 10914: 22, 51015: 23, 59702: 24,
    19015: 25, 13613: 26, 13314: 27, 11107: 28, 53708: 30, 52414: 29,
    50119: 31, 11620: 32, 11120: 33, 13706: 34, 11215: 35, 13213: 36,
    15306: 37, 50108: 38, 17408: 42, 52415: 43, 54805: 44, 15009: 45,
    19614: 46, 19908: 47, 54507: 48, 14111: 49, 53806: 50, 52809: 51,
    54309: 52, 16612: 53, 14214: 54, 10916: 55, 12107: 56, 13119: 57,
    15217: 58, 19016: 59, 53612: 60, 15016: 61, 17108: 62, 12312: 63,
    13215: 64, 12313: 65, 59903: 66, 10812: 67, 52417: 68, 59804: 70,
    54211: 71, 11123: 72,
}


HS_MAGIC = bytes.fromhex("224a6700")
HS_BASE_KEY = bytes.fromhex("9964b1b06b038d7fb77db6a754908b73")
HS_IFIX = struct.pack("<Q", 0x1FD45F460E2CDBD0)
HS_MODES = ("cbc", "ecb", "ctr", "cfb", "ofb")


def hs_derive_key(name):
    h = 0
    for ch in name:
        c = ord(ch)
        if 97 <= c <= 122:
            c -= 32
        h = (h * 31 + c) & 0xFFFFFFFF
    return bytes(b ^ ((h >> ((i & 3) * 8)) & 0xFF) for i, b in enumerate(HS_BASE_KEY))


def _hs_tables():
    sbox = [0] * 256
    p = q = 1
    while True:
        p = p ^ ((p << 1) & 0xFF) ^ (0x1B if p & 0x80 else 0)
        q ^= q << 1
        q ^= q << 2
        q ^= q << 4
        q &= 0xFF
        if q & 0x80:
            q ^= 0x09
        x = q ^ ((q << 1) | (q >> 7)) & 0xFF ^ ((q << 2) | (q >> 6)) & 0xFF \
            ^ ((q << 3) | (q >> 5)) & 0xFF ^ ((q << 4) | (q >> 4)) & 0xFF
        sbox[p] = (x ^ 0x63) & 0xFF
        if p == 1:
            break
    sbox[0] = 0x63
    inv = [0] * 256
    for i, v in enumerate(sbox):
        inv[v] = i
    return sbox, inv


HS_SBOX, HS_INV = _hs_tables()


def _hs_xt(a):
    return ((a << 1) ^ 0x1B) & 0xFF if a & 0x80 else a << 1


def _hs_mul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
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
            elif nk > 6 and i % nk == 4:
                t = [HS_SBOX[b] for b in t]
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
                    n += [M[2][a0] ^ M[3][a1] ^ a2 ^ a3, a0 ^ M[2][a1] ^ M[3][a2] ^ a3,
                          a0 ^ a1 ^ M[2][a2] ^ M[3][a3], M[3][a0] ^ a1 ^ a2 ^ M[2][a3]]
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
                    n += [M[14][a0] ^ M[11][a1] ^ M[13][a2] ^ M[9][a3],
                          M[9][a0] ^ M[14][a1] ^ M[11][a2] ^ M[13][a3],
                          M[13][a0] ^ M[9][a1] ^ M[14][a2] ^ M[11][a3],
                          M[11][a0] ^ M[13][a1] ^ M[9][a2] ^ M[14][a3]]
                s = n
        return bytes(s)


def _hs_xor(a, b):
    return bytes(x ^ y for x, y in zip(a, b))


def _hs_decrypt(body, key, mode):
    a = HsAES(key)
    blocks = [body[i:i + 16] for i in range(0, len(body), 16)]
    iv = bytes(16)
    out = []
    if mode == "ecb":
        out = [a.dec(b) for b in blocks]
    elif mode == "cbc":
        prev = iv
        for b in blocks:
            out.append(_hs_xor(a.dec(b), prev))
            prev = b
    elif mode == "ctr":
        ctr = int.from_bytes(iv, "big")
        for b in blocks:
            out.append(_hs_xor(b, a.enc(ctr.to_bytes(16, "big"))))
            ctr = (ctr + 1) % (1 << 128)
    elif mode == "cfb":
        prev = iv
        for b in blocks:
            out.append(_hs_xor(b, a.enc(prev)))
            prev = b
    else:
        prev = iv
        for b in blocks:
            prev = a.enc(prev)
            out.append(_hs_xor(b, prev))
    return b"".join(out)


def _hs_encrypt_cbc(plain, key):
    pad = 16 - len(plain) % 16
    data = plain + bytes([pad]) * pad
    a = HsAES(key)
    prev, out = bytes(16), []
    for i in range(0, len(data), 16):
        prev = a.enc(_hs_xor(data[i:i + 16], prev))
        out.append(prev)
    return b"".join(out)


def _hs_entropy(b):
    if not b:
        return 8.0
    c = _hs_Counter(b)
    return -sum(v / len(b) * _hs_math.log2(v / len(b)) for v in c.values())


def _hs_valid(plain):
    head = plain[:256]
    magics = (HS_IFIX, b"\x78\x01", b"\x78\x9c", b"\x78\xda", b"\x1f\x8b", b"PK\x03\x04")
    if any(head.startswith(m) for m in magics) or _hs_entropy(head) < 6.0:
        return True
    return sum(32 <= x < 127 or x in (9, 10, 13) for x in head) / max(len(head), 1) > 0.85


def _hs_keys():
    kf = HERE / "keys.txt"
    raw = []
    if kf.exists():
        for line in kf.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                h = _hs_bin.unhexlify(line)
                if len(h) in (16, 24, 32):
                    raw.append(h)
            except Exception:
                pass
            raw.append(line.encode("utf-8"))
    keys = []
    for k in raw:
        if len(k) in (16, 24, 32):
            keys.append(k)
        elif len(k) < 32:
            n = 16 if len(k) < 16 else 24 if len(k) < 24 else 32
            keys.append(k.ljust(n, b"\0"))
    return keys


def hs_decode(path, data=None):
    if data is None:
        data = Path(path).read_bytes()
    if data[:4] != HS_MAGIC or len(data) < 24 or (len(data) - 8) % 16:
        raise ValueError("not an HS file")

    size = struct.unpack_from("<I", data, 4)[0]
    body = data[8:]
    pad = len(body) - size
    base = os.path.basename(str(path))
    keys = list(dict.fromkeys([hs_derive_key(os.path.splitext(base)[0]), hs_derive_key(base)] + _hs_keys()))
    for key, mode in _hs_it.product(keys, HS_MODES):
        if not (1 <= pad <= 16):
            break
        if mode in ("cbc", "ecb"):
            a = HsAES(key)
            if mode == "cbc":
                prev = body[-32:-16] if len(body) >= 32 else bytes(16)
                tail = _hs_xor(a.dec(body[-16:]), prev)
            else:
                tail = a.dec(body[-16:])
            if tail[16 - pad:] != bytes([pad]) * pad:
                continue
        full = _hs_decrypt(body, key, mode)
        if full[size:] != bytes([pad]) * pad:
            continue
        plain = full[:size]
        if not _hs_valid(plain):
            continue
        for how, fn in (("zlib", _hs_zlib.decompress), ("gzip", _hs_gzip.decompress)):
            try:
                return {"plain": fn(plain), "how": how, "key": key, "mode": mode,
                        "zhead": plain[:2] if how == "zlib" else None}
            except Exception:
                pass
        return {"plain": plain, "how": "raw", "key": key, "mode": mode, "zhead": None}


def hs_encode(plain, meta):
    payload = plain
    if meta["how"] == "zlib":
        level = {0x01: 1, 0x5E: 4, 0x9C: 6, 0xDA: 9}.get(meta["zhead"][1], 9)
        payload = _hs_zlib.compress(plain, level)
    elif meta["how"] == "gzip":
        payload = _hs_gzip.compress(plain, 9, mtime=0)
    if meta["mode"] != "cbc":
        raise ValueError("unsupported mode")
    return HS_MAGIC + struct.pack("<I", len(payload)) + _hs_encrypt_cbc(payload, meta["key"])


TH_MAGIC_INT = 0x1FD45F460E2CDBD0
_TH_TYPE_RE = _th_re.compile(r', [^,\[\]]+, Version=[^,]+, Culture=[^,]+, PublicKeyToken=[^,\[\]]+')
_TH_BAD_XML = _th_re.compile('[\x00-\x08\x0b\x0c\x0d\x0e-\x1f\ufffe\uffff]')

T_PERSONAL_BTN = "Assets.Scripts.GameSystem.PersonalButton"
T_PLAYERBASE = "LDataProvider.PlayerBase"
T_LIST_UINT_FULL = ("System.Collections.Generic.List`1[[System.UInt32, mscorlib, "
                    "Version=4.0.0.0, Culture=neutral, PublicKeyToken=b77a5c561934e089]], mscorlib, "
                    "Version=4.0.0.0, Culture=neutral, PublicKeyToken=b77a5c561934e089")
T_LIST_UINT_SHORT = "System.Collections.Generic.List`1[[System.UInt32]]"

TH_LDC, TH_LDARG, TH_LDLOC, TH_STLOC = 143, 164, 72, 36
TH_LDFLD, TH_STFLD = 167, 75
TH_CALL, TH_CALLVIRT = 122, 138
TH_CEQ, TH_BRFALSE, TH_BRTRUE, TH_RET, TH_HEADER = 166, 134, 127, 173, 146


class ThReader(object):
    def __init__(self, data):
        self.d, self.p = data, 0

    def _need(self, n):
        if self.p + n > len(self.d):
            raise EOFError("short read")


    def u8(self):
        self._need(1); v = self.d[self.p]; self.p += 1; return v

    def i32(self):
        self._need(4); v = struct.unpack_from('<i', self.d, self.p)[0]; self.p += 4; return v

    def u64(self):
        self._need(8); v = struct.unpack_from('<Q', self.d, self.p)[0]; self.p += 8; return v

    def string(self):
        n = shift = 0
        while True:
            b = self.u8()
            n |= (b & 0x7F) << shift
            shift += 7
            if not (b & 0x80):
                break
        self._need(n)
        raw = self.d[self.p:self.p + n]
        self.p += n
        return raw.decode('utf-8')


class ThWriter(object):
    def __init__(self):
        self.b = bytearray()

    def u8(self, v): self.b.append(v & 0xFF)
    def i32(self, v): self.b += struct.pack('<i', v)
    def u64(self, v): self.b += struct.pack('<Q', v)

    def string(self, s):
        raw = s.encode('utf-8')
        n = len(raw)
        while True:
            part = n & 0x7F
            n >>= 7
            if n:
                self.b.append(part | 0x80)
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
            if kind == 0:
                m['gen'].append((0, r.i32()))
            elif kind == 1:
                m['gen'].append((1, [r.u8() for _ in range(r.u8())]))
            else:
                raise ValueError("bad generic kind")

    if patched:
        m['id'] = r.i32()
    return m


def th_parse_bytes(data):
    r = ThReader(data)
    magic = r.u64()
    if magic != TH_MAGIC_INT:
        raise ValueError("not an IFix file")

    m = {'bridge': r.string()}
    m['types'] = [r.string() for _ in range(r.i32())]
    bodies = []
    for _ in range(r.i32()):
        ins = [(r.i32(), r.i32()) for _ in range(r.i32())]
        hs = [tuple(r.i32() for _ in range(6)) for _ in range(r.i32())]
        bodies.append({'ins': ins, 'handlers': hs})
    m['bodies'] = bodies
    m['methods'] = [_th_read_method(r) for _ in range(r.i32())]
    m['strings'] = [r.string() for _ in range(r.i32())]
    fields = []
    for _ in range(r.i32()):
        fields.append({'flag': r.u8(), 'type': r.i32(), 'name': r.string()})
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
    if r.p != len(data):
        raise ValueError("read ended at %d but file length is %d - structure mismatch" % (r.p, len(data)))
    return m


def _th_write_method(w, m, patched=False):
    w.u8(m['flag']); w.i32(m['type']); w.string(m['name'])
    w.i32(len(m['params']))
    for t in m['params']:
        w.i32(t)
    if m['flag'] == 1:
        w.i32(len(m['gen']))
        for kind, val in m['gen']:
            w.u8(kind)
            if kind == 0:
                w.i32(val)
            else:
                w.u8(len(val))
                for v in val:
                    w.u8(v)
    if patched:
        w.i32(m['id'])


def th_build_bytes(m):
    w = ThWriter()
    w.u64(TH_MAGIC_INT)
    w.string(m['bridge'])
    w.i32(len(m['types']))
    for t in m['types']:
        w.string(t)
    w.i32(len(m['bodies']))
    for b in m['bodies']:
        w.i32(len(b['ins']))
        for c, o in b['ins']:
            w.i32(c); w.i32(o)
        w.i32(len(b['handlers']))
        for h in b['handlers']:
            for v in h:
                w.i32(v)
    w.i32(len(m['methods']))
    for x in m['methods']:
        _th_write_method(w, x)
    w.i32(len(m['strings']))
    for s in m['strings']:
        w.string(s)
    w.i32(len(m['fields']))
    for f in m['fields']:
        w.u8(f['flag']); w.i32(f['type']); w.string(f['name'])
    w.i32(m['res_a'])
    w.i32(len(m['storeys']))
    for s in m['storeys']:
        w.i32(len(s['fields']))
        for v in s['fields']:
            w.i32(v)
        w.i32(s['ctor'])
        for key in ('list_a', 'list_b', 'list_c'):
            w.i32(len(s[key]))
            for v in s[key]:
                w.i32(v)
    w.string(m['wrappers'])
    w.string(m['suffix'])
    w.i32(len(m['patched']))
    for x in m['patched']:
        _th_write_method(w, x, True)
    w.i32(m['trailer'])
    return bytes(w.b)


def _th_put(el, s):
    if s == '':
        return
    if _TH_BAD_XML.search(s):
        el.set('b64', _th_b64.b64encode(s.encode('utf-8')).decode('ascii'))
    else:
        el.text = s


def _th_get(el):
    b = el.get('b64')
    return _th_b64.b64decode(b).decode('utf-8') if b is not None else (el.text or '')


def _th_short(full):
    return _TH_TYPE_RE.sub('', full)


def _th_ints(lst):
    return ','.join(str(v) for v in lst)


def _th_unints(s):
    s = (s or '').strip()
    return [int(v) for v in s.split(',')] if s else []


def _th_add_params(parent, params):
    pe = ET.SubElement(parent, 'Params', count=str(len(params)))
    for t in params:
        ET.SubElement(pe, 'Param', type=str(t))


def _th_add_gen(parent, gen):
    ge = ET.SubElement(parent, 'GenericArgs', count=str(len(gen)))
    for kind, val in gen:
        if kind == 0:
            ET.SubElement(ge, 'Arg', kind='0', type=str(val))
        else:
            ET.SubElement(ge, 'Arg', kind='1', types=' '.join(str(v) for v in val))


def th_model_to_xml(m):
    root = ET.Element('IFixPatch', magic='0x%016X' % TH_MAGIC_INT)
    _th_put(ET.SubElement(root, 'InterfaceBridge'), m['bridge'])
    te = ET.SubElement(root, 'ExternTypes', count=str(len(m['types'])))
    for i, t in enumerate(m['types']):
        _th_put(ET.SubElement(te, 'Type', index=str(i)), t)
    be = ET.SubElement(root, 'MethodBodies', count=str(len(m['bodies'])))
    for i, b in enumerate(m['bodies']):
        bx = ET.SubElement(be, 'Body', index=str(i))
        ie = ET.SubElement(bx, 'Instructions', count=str(len(b['ins'])))
        for c, o in b['ins']:
            ET.SubElement(ie, 'I', c=str(c), o=str(o))
        he = ET.SubElement(bx, 'ExceptionHandlers', count=str(len(b['handlers'])))
        for h in b['handlers']:
            ET.SubElement(he, 'Handler', v=' '.join(str(v) for v in h))
    me = ET.SubElement(root, 'ExternMethods', count=str(len(m['methods'])))
    for i, x in enumerate(m['methods']):
        mx = ET.SubElement(me, 'Method', index=str(i), flag=str(x['flag']),
                           declaringType=str(x['type']),
                           declaringTypeName=_th_short(m['types'][x['type']]), name=x['name'])
        _th_add_params(mx, x['params'])
        if x['flag'] == 1:
            _th_add_gen(mx, x['gen'])
    se = ET.SubElement(root, 'InternStrings', count=str(len(m['strings'])))
    for i, s in enumerate(m['strings']):
        _th_put(ET.SubElement(se, 'String', index=str(i)), s)
    fe = ET.SubElement(root, 'ExternFields', count=str(len(m['fields'])))
    for i, f in enumerate(m['fields']):
        ET.SubElement(fe, 'Field', index=str(i), flag=str(f['flag']), declaringType=str(f['type']),
                      declaringTypeName=_th_short(m['types'][f['type']]), name=f['name'])
    re_ = ET.SubElement(root, 'Reserved', a=str(m['res_a']), b=str(len(m['storeys'])))
    for s in m['storeys']:
        ET.SubElement(re_, 'Storey', ctor=str(s['ctor']), fields=_th_ints(s['fields']),
                      listA=_th_ints(s['list_a']), listB=_th_ints(s['list_b']),
                      listC=_th_ints(s['list_c']))
    _th_put(ET.SubElement(root, 'WrappersManager'), m['wrappers'])
    _th_put(ET.SubElement(root, 'AssemblySuffix'), m['suffix'])
    pe = ET.SubElement(root, 'PatchedMethods', count=str(len(m['patched'])))
    for i, x in enumerate(m['patched']):
        px = ET.SubElement(pe, 'PatchedMethod', index=str(i), flag=str(x['flag']),
                           declaringType=str(x['type']),
                           declaringTypeName=_th_short(m['types'][x['type']]),
                           name=x['name'], id=str(x['id']))
        _th_add_params(px, x['params'])
        if x['flag'] == 1:
            _th_add_gen(px, x['gen'])
    ET.SubElement(root, 'Trailer', value=str(m['trailer']))
    return root


def _th_need(root, tag):
    el = root.find(tag)
    if el is None:
        raise ValueError(f"missing {tag}")
    return el


def _th_read_params(el):
    pe = el.find('Params')
    return [] if pe is None else [int(p.get('type')) for p in pe.findall('Param')]


def _th_read_gen(el):
    gen = []
    ge = el.find('GenericArgs')
    if ge is not None:
        for a in ge.findall('Arg'):
            if int(a.get('kind')) == 0:
                gen.append((0, int(a.get('type'))))
            else:
                gen.append((1, [int(v) for v in (a.get('types') or '').split()]))
    return gen


def th_xml_to_model(root):
    if root.tag != 'IFixPatch':
        raise ValueError("no xml" % root.tag)
    m = {'bridge': _th_get(_th_need(root, 'InterfaceBridge')),
         'types': [_th_get(t) for t in _th_need(root, 'ExternTypes').findall('Type')]}
    bodies = []
    for b in _th_need(root, 'MethodBodies').findall('Body'):
        ins = [(int(i.get('c')), int(i.get('o'))) for i in _th_need(b, 'Instructions').findall('I')]
        hs = []
        he = b.find('ExceptionHandlers')
        if he is not None:
            for h in he.findall('Handler'):
                vals = tuple(int(v) for v in h.get('v').split())
                if len(vals) != 6:
                    raise ValueError("<Handler v=...> needs a 6 digit number")
                hs.append(vals)
        bodies.append({'ins': ins, 'handlers': hs})
    m['bodies'] = bodies
    m['methods'] = [{'flag': int(x.get('flag')), 'type': int(x.get('declaringType')),
                     'name': x.get('name'), 'params': _th_read_params(x), 'gen': _th_read_gen(x)}
                    for x in _th_need(root, 'ExternMethods').findall('Method')]
    m['strings'] = [_th_get(s) for s in _th_need(root, 'InternStrings').findall('String')]
    m['fields'] = [{'flag': int(f.get('flag')), 'type': int(f.get('declaringType')), 'name': f.get('name')}
                   for f in _th_need(root, 'ExternFields').findall('Field')]
    res = _th_need(root, 'Reserved')
    m['res_a'] = int(res.get('a'))
    m['storeys'] = [{'ctor': int(s.get('ctor')), 'fields': _th_unints(s.get('fields')),
                     'list_a': _th_unints(s.get('listA')), 'list_b': _th_unints(s.get('listB')),
                     'list_c': _th_unints(s.get('listC'))} for s in res.findall('Storey')]
    m['wrappers'] = _th_get(_th_need(root, 'WrappersManager'))
    m['suffix'] = _th_get(_th_need(root, 'AssemblySuffix'))
    m['patched'] = [{'flag': int(x.get('flag')), 'type': int(x.get('declaringType')),
                     'name': x.get('name'), 'params': _th_read_params(x), 'gen': _th_read_gen(x),
                     'id': int(x.get('id'))}
                    for x in _th_need(root, 'PatchedMethods').findall('PatchedMethod')]
    m['trailer'] = int(_th_need(root, 'Trailer').get('value'))
    return m


def run_ifix(name, patch):
    src = find_file(name)
    if src is None:
        return []
    original = src.read_bytes()
    meta = None
    zprefix = None
    data = original
    try:
        if original[:4] == HS_MAGIC:
            meta = hs_decode(src, original)
            data = meta["plain"]
        if data[:8] != struct.pack("<Q", TH_MAGIC_INT):
            zpos = data.find(K_ZMAGIC, 0, 32)
            dec = k_decompress(data) if zpos >= 0 else None
            if dec is not None:
                zprefix, data = data[:zpos], dec
        root = th_model_to_xml(th_parse_bytes(data))
        if th_build_bytes(th_xml_to_model(root)) != data:
            raise ValueError("round trip mismatch")
        result = patch(root)
        out = th_build_bytes(th_xml_to_model(root))
        _IFIX_CHANGED[name] = (out != data)
        if zprefix is not None:
            out = k_pack_like(out, zprefix)
        if meta is not None:
            out = hs_encode(out, meta)
        if _IFIX_CHANGED[name]:
            dst = to_work(src)
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_bytes(out)
            mark_edited(str(dst))
        return result
    except BaseException:
        raise


def th_set_count(root, sec):
    node = root.find(sec)
    node.set("count", str(len(list(node))))


def th_find_type(root, prefix):
    for e in root.find("ExternTypes"):
        if (e.text or "").startswith(prefix):
            return int(e.attrib["index"])
    return None


def th_add_type(root, text):
    node = root.find("ExternTypes")
    idx = len(list(node))
    ET.SubElement(node, "Type", {"index": str(idx)}).text = text
    th_set_count(root, "ExternTypes")
    return idx


def th_get_or_add_type(root, prefix, full_text):
    idx = th_find_type(root, prefix)
    return idx if idx is not None else th_add_type(root, full_text)


def th_type_index(root, prefix):
    i = th_find_type(root, prefix)
    if i is None:
        raise ValueError("type not found")
    return i


def th_get_or_add_method(root, type_idx, type_name, name, param_types):
    node = root.find("ExternMethods")
    for e in node:
        if e.attrib.get("declaringTypeName") == type_name and e.attrib.get("name") == name:
            if [p.attrib["type"] for p in e.find("Params")] == [str(x) for x in param_types]:
                return int(e.attrib["index"])
    idx = len(list(node))
    m = ET.SubElement(node, "Method", {"index": str(idx), "flag": "0", "declaringType": str(type_idx),
                                       "declaringTypeName": type_name, "name": name})
    ps = ET.SubElement(m, "Params", {"count": str(len(param_types))})
    for t in param_types:
        ET.SubElement(ps, "Param", {"type": str(t)})
    th_set_count(root, "ExternMethods")
    return idx


def th_get_or_add_field(root, type_idx, type_name, name):
    node = root.find("ExternFields")
    for e in node:
        if e.attrib.get("declaringTypeName") == type_name and e.attrib.get("name") == name:
            return int(e.attrib["index"])
    idx = len(list(node))
    ET.SubElement(node, "Field", {"index": str(idx), "flag": "0", "declaringType": str(type_idx),
                                  "declaringTypeName": type_name, "name": name})
    th_set_count(root, "ExternFields")
    return idx


def th_find_field(root, type_name, name):
    for e in root.find("ExternFields"):
        if e.attrib.get("declaringTypeName") == type_name and e.attrib.get("name") == name:
            return int(e.attrib["index"])
    return None


def th_find_method(root, type_name, name):
    for e in root.find("ExternMethods"):
        if e.attrib.get("declaringTypeName") == type_name and e.attrib.get("name") == name:
            return int(e.attrib["index"])
    return None


def th_make_body(root, instrs, index=None):
    bodies = root.find("MethodBodies")
    if index is None:
        index = len(list(bodies))
        body = ET.SubElement(bodies, "Body", {"index": str(index)})
        ET.SubElement(body, "Instructions")
        ET.SubElement(body, "ExceptionHandlers", {"count": "0"})
    else:
        body = bodies[index]
    ins = body.find("Instructions")
    for ch in list(ins):
        ins.remove(ch)
    for c, o in instrs:
        ET.SubElement(ins, "I", {"c": str(c), "o": str(o)})
    ins.set("count", str(len(instrs)))
    th_set_count(root, "MethodBodies")
    return index


def th_install_patch(root, type_idx, type_name, name, params, instrs):
    pm = root.find("PatchedMethods")
    ids = [p.attrib["id"] for p in pm]
    for p in pm:
        if p.attrib.get("declaringTypeName") == type_name and p.attrib.get("name") == name:
            if ids.count(p.attrib["id"]) > 1:
                p.set("id", str(th_make_body(root, instrs)))
                return "updated"

            th_make_body(root, instrs, int(p.attrib["id"]))
            return "updated"
    body_idx = th_make_body(root, instrs)
    new = ET.SubElement(pm, "PatchedMethod", {
        "index": "0", "flag": "0", "declaringType": str(type_idx),
        "declaringTypeName": type_name, "name": name, "id": str(body_idx)})
    new.set("index", str(len(list(pm)) - 1))
    ps = ET.SubElement(new, "Params", {"count": str(len(params))})
    for t in params:
        ET.SubElement(ps, "Param", {"type": str(t)})
    th_set_count(root, "PatchedMethods")
    return "added"


def th_host_prologue(root):
    host_idx = th_find_method(root, "Kyrios.KyriosFramework", "get_hostLogic")
    cap_idx = th_find_field(root, T_PLAYERBASE, "CaptainId")
    if host_idx is None or cap_idx is None:
        raise ValueError("host logic not found")

    virt = None
    for b in root.find("MethodBodies"):
        ins = [(int(i.attrib["c"]), int(i.attrib["o"])) for i in b.find("Instructions")]
        for k in range(len(ins) - 2):
            if ins[k] == (TH_CALL, host_idx) and ins[k + 1][0] == TH_CALLVIRT and ins[k + 2] == (TH_LDFLD, cap_idx):
                virt = ins[k + 1][1]
                break
        if virt is not None:
            break
    if virt is None:
        virt = 65565

    return host_idx, virt, cap_idx


def th_chain_body(prologue, pairs, default=0):
    ins = list(prologue)
    for hero, val in pairs:
        ins += [(TH_LDLOC, 0), (TH_LDC, hero), (TH_CEQ, 0), (TH_BRFALSE, 3), (TH_LDC, val), (TH_RET, 1)]
    ins += [(TH_LDC, default), (TH_RET, 1)]
    return ins


def patch_personal_button(entries):
    def patch(root):
        host_idx, virt, cap_idx = th_host_prologue(root)
        prologue = [
            (TH_HEADER, 196616), (TH_LDC, 0), (TH_STLOC, 0),
            (TH_CALL, host_idx), (TH_STLOC, 1), (TH_LDLOC, 1), (TH_BRFALSE, 9),
            (TH_LDLOC, 1), (TH_CALLVIRT, virt), (TH_STLOC, 2), (TH_LDLOC, 2), (TH_BRFALSE, 4),
            (TH_LDLOC, 2), (TH_LDFLD, cap_idx), (TH_STLOC, 0),
        ]
        tidx = th_type_index(root, T_PERSONAL_BTN + ",")
        is_open = [(e["hero"], 1) for e in entries]
        btn_id = [(e["hero"], e["skin"]) for e in entries]
        full = [(e["hero"], 1) for e in entries if e["full"]]
        out = [("IsOpen", th_install_patch(root, tidx, T_PERSONAL_BTN, "IsOpen", [], th_chain_body(prologue, is_open))),
               ("get_PersonalBtnId", th_install_patch(root, tidx, T_PERSONAL_BTN, "get_PersonalBtnId", [],
                                                      th_chain_body(prologue, btn_id)))]
        if full:
            out.append(("IsUseFullAxis", th_install_patch(root, tidx, T_PERSONAL_BTN, "IsUseFullAxis", [],
                                                          th_chain_body(prologue, full))))
        else:
            out.append(("IsUseFullAxis", "skipped (no skin uses FullAxis, existing game data untouched)"))
        return out
    return patch


def patch_add_hero(entries):
    def patch(root):
        t_uint = th_type_index(root, "System.UInt32,")
        t_bool = th_type_index(root, "System.Boolean,")
        t_pb = th_get_or_add_type(root, T_PLAYERBASE + ",", T_PLAYERBASE +
                                  ", Project.Plugins_d, Version=1.0.0.0, Culture=neutral, PublicKeyToken=null")
        t_list = th_get_or_add_type(root, "System.Collections.Generic.List`1[[System.UInt32,", T_LIST_UINT_FULL)
        m_contains = th_get_or_add_method(root, t_list, T_LIST_UINT_SHORT, "Contains", [t_uint])
        m_add = th_get_or_add_method(root, t_list, T_LIST_UINT_SHORT, "Add", [t_uint])
        m_added = th_get_or_add_method(root, t_pb, T_PLAYERBASE, "OnAddedHero", [t_uint, t_bool, t_uint, t_bool])
        m_count = th_get_or_add_method(root, t_list, T_LIST_UINT_SHORT, "get_Count", [])
        f_ids = th_get_or_add_field(root, t_pb, T_PLAYERBASE, "_heroIds")
        f_cap = th_get_or_add_field(root, t_pb, T_PLAYERBASE, "CaptainId")
        f_bid = th_get_or_add_field(root, t_pb, T_PLAYERBASE, "broadcastID")
        f_pbtn = th_get_or_add_field(root, t_pb, T_PLAYERBASE, "PersonalButtonID")
        L, A, F, C, R_ = TH_LDARG, TH_LDC, TH_LDFLD, TH_CALL, TH_RET
        ins = [
            (TH_HEADER, 5),
            (L, 1), (TH_BRTRUE, 2), (R_, 0),
            (L, 0), (F, f_ids), (L, 1), (C, (2 << 16) | m_contains), (TH_BRFALSE, 2), (R_, 0),
            (L, 0), (F, f_ids), (L, 1), (C, (2 << 16) | m_add),
            (L, 0), (L, 1), (L, 2), (L, 3), (L, 4), (C, (5 << 16) | m_added),
            (L, 0), (F, f_ids), (C, (1 << 16) | m_count), (A, 1), (TH_CEQ, 0), (TH_BRFALSE, 4),
            (L, 0), (L, 1), (TH_STFLD, f_cap),
        ]
        for e in entries:
            sets = []
            if e["pb"] is not None:
                sets.append((f_pbtn, e["pb"]))
            if e["bid"] is not None:
                sets.append((f_bid, e["bid"]))
            if not sets:
                continue
            block = []
            for fld, val in sets:
                block += [(L, 0), (A, val), (TH_STFLD, fld)]
            block += [(R_, 0)]
            ins += [(L, 1), (A, e["hero"]), (TH_CEQ, 0), (TH_BRFALSE, len(block) + 1)] + block
        ins += [(R_, 0)]
        return [("AddHero", th_install_patch(root, t_pb, T_PLAYERBASE, "AddHero",
                                             [t_uint, t_bool, t_uint, t_bool], ins))]
    return patch


def _th_rank(skin):
    both = skin in SKIN_BUTTON and skin in SKIN_BILL
    anyd = skin in SKIN_BUTTON or skin in SKIN_BILL
    return (both, anyd, skin)


def th_build_entries(skins):
    cands = {}
    for skin in sorted(skins):
        cands.setdefault(skin // 100, []).append(skin)
    dup_skins, dup_heroes, entries = 0, 0, []
    for hero in sorted(cands):
        lst = cands[hero]
        best = max(lst, key=_th_rank)
        if len(lst) > 1:
            dup_skins += len(lst) - 1
            dup_heroes += 1
        entries.append({"hero": hero, "skin": best, "pb": SKIN_BUTTON.get(best),
                        "bid": SKIN_BILL.get(best), "full": hero in FULL_AXIS_HEROES})
    if dup_skins:
        pass
    return entries


BILL_TARGETS = [
    ("ResBillboardCfg", "SkinID", True),
    ("ResBillboardSkinCfg", "SkinIDs", False),
]

HEADER_SIZE = 0x8C
MSES_MAGIC = b"MSES"
ZSTD_HEADER = b'"J\x00\xef'
ZSTD_FRAME = b'(\xb5/\xfd'

SCHEMAS = {
    "ResBillboardCfg": [
        ("ID", "u32"), ("Type", "u32"), ("Flag1", "u8"), ("BillboardID", "u32"),
        ("Flag2", "u8"), ("Flag3", "u8"), ("Name", "str"), ("SkinID", "u32"), ("Extra", "u32"),
    ],
    "ResBillboardSkinCfg": [
        ("BillboardID", "u32"), ("SkinIDs", "u32list"),
    ],
}


def decompress_data(data: bytes) -> Optional[bytes]:
    if not HAS_ZSTD:
        return None
    start = data.find(ZSTD_FRAME)
    if start == -1:
        return None
    payload = data[start:]

    def attempt(dctx):
        for fn in (lambda: dctx.stream_reader(BytesIO(payload)).read(),
                   lambda: dctx.decompressobj().decompress(payload),
                   lambda: dctx.decompress(payload)):
            try:
                out = fn()
                if out:
                    return out
            except Exception:
                pass
        return None

    return attempt(zstd.ZstdDecompressor())


def read_record(buf: bytes, schema) -> list:
    pos, out = 0, []
    for fname, ftype in schema:
        if ftype == "u8":
            out.append((fname, ftype, str(buf[pos]))); pos += 1
        elif ftype == "u32":
            out.append((fname, ftype, str(struct.unpack_from("<I", buf, pos)[0]))); pos += 4
        elif ftype == "str":
            n = struct.unpack_from("<I", buf, pos)[0]; pos += 4
            out.append((fname, ftype, buf[pos:pos + n].rstrip(b"\0").decode("utf-8"))); pos += n
        elif ftype == "u32list":
            n = struct.unpack_from("<I", buf, pos)[0]; pos += 4
            out.append((fname, ftype, list(struct.unpack_from("<%dI" % n, buf, pos)))); pos += 4 * n
    if pos != len(buf):
        raise ValueError("schema mismatch (%d bytes left)" % (len(buf) - pos))
    return out


def write_record(rec_el, schema) -> bytes:
    b = bytearray()
    for fname, ftype in schema:
        el = rec_el.find(fname)
        if el is None:
            raise ValueError("missing field <%s>" % fname)
        text = (el.text or "").strip()
        if ftype == "u8":
            b += struct.pack("<B", int(text or 0))
        elif ftype == "u32":
            b += struct.pack("<I", int(text or 0))
        elif ftype == "str":
            s = text.encode("utf-8") + b"\0"
            b += struct.pack("<I", len(s)) + s
        elif ftype == "u32list":
            items = el.findall("Item")
            if items:
                vals = [int(v.text) for v in items]
            else:
                vals = [int(v.strip()) for v in text.split(",") if v.strip()]
            b += struct.pack("<I", len(vals)) + struct.pack("<%dI" % len(vals), *vals)
    return bytes(b)


def save_xml(root, path):
    pretty = minidom.parseString(ET.tostring(root, encoding="utf-8")).toprettyxml(indent="  ")
    lines = [l for l in pretty.splitlines() if l.strip()]
    lines[0] = '<?xml version="1.0" encoding="utf-8"?>'
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")


def mses_to_xml(data: bytes, name: str):
    if data[:4] != MSES_MAGIC:
        _die(f"not an MSES file: {name}")
    version, unk, _count = struct.unpack_from("<3I", data, 4)
    schema = SCHEMAS.get(name)

    root = ET.Element("MSES", {
        "name": name, "version": str(version), "unknown": str(unk),
        "block10": data[0x10:0x40].hex(),
        "encoding": data[0x40:0x60].rstrip(b"\0").decode(),
        "tail80": data[0x80:HEADER_SIZE].hex(),
    })
    pos = HEADER_SIZE
    while pos + 4 <= len(data):
        ln = struct.unpack_from("<I", data, pos)[0]
        body = data[pos + 4:pos + 4 + ln]
        pos += 4 + ln
        rec = ET.SubElement(root, "Xenz")
        try:
            fields = read_record(body, schema) if schema else None
        except Exception:
            fields = None
        if fields is None:
            rec.set("raw", body.hex())
            continue
        for fname, ftype, val in fields:
            ET.SubElement(rec, fname).text = ", ".join(map(str, val)) if ftype == "u32list" else val
    return root


def xml_to_mses(root):
    schema = SCHEMAS.get(root.get("name"))

    body, recs = bytearray(), root.findall("Xenz")
    for r in recs:
        if r.get("raw") is not None:
            rec = bytes.fromhex(r.get("raw"))
        elif schema:
            rec = write_record(r, schema)
        else:
            raise ValueError("unknown schema")
        body += struct.pack("<I", len(rec)) + rec

    hdr = bytearray(HEADER_SIZE)
    hdr[0:4] = MSES_MAGIC
    struct.pack_into("<3I", hdr, 4, int(root.get("version", 7)), int(root.get("unknown", 0)), len(recs))
    hdr[0x10:0x40] = bytes.fromhex(root.get("block10", "61" * 32 + "00" * 16))
    enc = root.get("encoding", "UTF-8").encode()
    hdr[0x40:0x40 + len(enc)] = enc
    hdr[0x60:0x80] = hashlib.md5(body).hexdigest().encode()
    hdr[0x80:HEADER_SIZE] = bytes.fromhex(root.get("tail80", "000000008c00000000000000"))

    return bytes(hdr) + bytes(body)


def prepare_bill_xml(name: str):
    src = find_file(name)
    if src is None:
        return None, None
    raw = src.read_bytes()
    data, prefix = k_open(raw)
    if data is None or data[:4] != MSES_MAGIC:
        return None, None
    return mses_to_xml(data, name), src


def find_entry(root, bill_id: int, need_name: bool):
    for x in root.findall("Yuki"):
        try:
            if int(x.findtext("BillboardID", "-1")) != bill_id:
                continue
        except ValueError:
            continue
        if need_name and not (x.findtext("Name") or "").strip():
            continue
        return x
    return None


def zero_last2(entry, tag: str):
    el = entry.find(tag)
    try:
        vals = [int(v) for v in (el.text or "").split(",")]
    except (AttributeError, ValueError):
        return None
    new = [v // 100 * 100 for v in vals]
    old_s, new_s = ", ".join(map(str, vals)), ", ".join(map(str, new))
    el.text = new_s
    return old_s, new_s


def run_billboard(bill_ids):
    summary = {b: ["", []] for b in bill_ids}
    for name, tag, need_name in BILL_TARGETS:
        root, src = prepare_bill_xml(name)
        if root is None:
            for b in bill_ids:
                summary[b][1].append(f"{name}: Not found")
            continue
        changed = False
        for b in bill_ids:
            entry = find_entry(root, b, need_name)
            if entry is None:
                summary[b][1].append(f"{name}: BillboardID Not found")
                continue
            summary[b][0] = summary[b][0] or (entry.findtext("Name") or "").strip()
            res = zero_last2(entry, tag)
            if res is None:
                summary[b][1].append(f"{name}: {tag} is not a number")
            elif res[0] == res[1]:
                summary[b][1].append(f"{name}: {tag} {res[0]} (already ends with 00)")
            else:
                changed = True
                summary[b][1].append(f"{name}: {tag} {res[0]} -> {res[1]}")
        if changed:
            dst = to_work(src)
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_bytes(xml_to_mses(root))
            mark_edited(str(dst))
    return summary


def stage_thanos(skins_text):
    global _THANOS_CHECKED
    notes = []
    if not os.path.isdir(res_path('Thanos')) or find_file("HeroSkin_1") is None:
        return
    skins = [int(s) for s in skins_text if len(s) >= 4]
    if not skins:
        return
    entries = th_build_entries(skins)
    steps = ['HeroSkin_1', 'HeroSkin_2', 'Billboard']
    r1, r2, summary = [], [], {}
    for step in progress(steps, 'Thanos '):
        try:
            if step == 'HeroSkin_1':
                r1 = run_ifix("HeroSkin_1", patch_personal_button(entries))
                if _IFIX_CHANGED.get("HeroSkin_1"):
                    _THANOS_EDITED.add("HeroSkin_1")
            elif step == 'HeroSkin_2':
                if any(e["pb"] is not None or e["bid"] is not None for e in entries):
                    r2 = run_ifix("HeroSkin_2", patch_add_hero(entries))
                    if _IFIX_CHANGED.get("HeroSkin_2"):
                        _THANOS_EDITED.add("HeroSkin_2")
            else:
                bill_ids = list(dict.fromkeys(e["bid"] for e in entries if e["bid"] is not None))
                summary = run_billboard(bill_ids) if bill_ids else {}
        except Exception as e:
            notes.append(('ERROR', f'{step} failed ({e})', ''))
    _THANOS_CHECKED = True
    no_ref = [e["skin"] for e in entries if e["pb"] is None and e["bid"] is None]
    if no_ref:
        notes.append(('WARN', 'No Thanos reference for skin(s): ' + ', '.join(map(str, no_ref)), ''))
    for b, (label, lines_) in summary.items():
        for ln in lines_:
            if 'Not found' in ln:
                notes.append(('WARN', ln, ''))
    for level, message, path in notes:
        if level == 'ERROR':
            saturn_error(message, path or None)
        else:
            saturn_warn(message, path or None)


def thanos_prune():
    folder = work_path('Thanos')
    if os.path.isdir(folder) and not os.listdir(folder):
        os.rmdir(folder)


SENIOR_REL = os.path.join(*SENIOR_REL_PARTS)


class SeniorLabel:
    headS = 0x8C
    C_offset = 0x0C
    md5Pos = 0x60


    seniorLabelStruct = (4, 4, 4, 0, 4, 4, 4, 4, 4)
    idChunk = 1

    def __init__(self, data):
        self.data = data
        self.records = self.readRecords()

    @staticmethod
    def toInt(chunk):
        return int.from_bytes(chunk, "little")

    @staticmethod
    def toBytes(value):
        return value.to_bytes(4, "little")

    def readRecords(self):
        records = []
        offset = self.headS
        while offset < len(self.data):
            chunks = []
            for width in self.seniorLabelStruct:
                if width == 0:
                    width = self.toInt(chunks[-1])
                chunks.append(self.data[offset:offset + width])
                offset += width
            records.append(chunks)
        return records

    def getSkinId(self, record):
        return self.toInt(record[self.idChunk])

    def pickTemplate(self, skinId):

        for record in self.records:
            if self.getSkinId(record) == skinId:
                return record
        contents = [record[self.idChunk + 1:] for record in self.records]
        common = max(contents, key=contents.count)
        return self.records[contents.index(common)]

    def addBaseSkin(self, skinId):
        """Add only the first form (ends with 00): 13215 -> 13200."""
        baseSkin = skinId // 100 * 100
        if baseSkin == skinId:
            return 0
        if baseSkin in {self.getSkinId(r) for r in self.records}:
            return 0
        record = list(self.pickTemplate(skinId))
        record[self.idChunk] = self.toBytes(baseSkin)

        body = self.data[self.headS:] + b"".join(record)
        result = bytearray(self.data[:self.headS] + body)
        result[self.C_offset:self.C_offset + 4] = self.toBytes(len(self.records) + 1)
        result[self.md5Pos:self.md5Pos + 32] = hashlib.md5(body).hexdigest().encode()

        self.data = bytes(result)
        self.records = self.readRecords()
        return 1


def senior_label_main():
    global _SENIOR_EDITED
    _SENIOR_EDITED = False
    path = Path(res_path(*SENIOR_REL_PARTS))
    if not path.is_file():
        return
    original = path.read_bytes()
    meta, zprefix, data = None, None, original
    if original[:4] == HS_MAGIC:
        meta = hs_decode(path, original)
        data = meta["plain"]
    zpos = data.find(K_ZMAGIC, 0, 32)
    if zpos >= 0:
        dec = k_decompress(data)
        if dec is not None:
            zprefix, data = data[:zpos], dec
    if len(data) < SeniorLabel.headS:
        raise ValueError("file too short")
    label = SeniorLabel(data)
    added = 0
    for skin in k_task_skins():
        added += label.addBaseSkin(skin)
    if not added:
        return
    out = label.data
    if zprefix is not None:
        out = k_pack_like(out, zprefix)
    if meta is not None:
        out = hs_encode(out, meta)
    dst = Path(work_path(*SENIOR_REL_PARTS))
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(out)
    mark_edited(str(dst))
    _SENIOR_EDITED = True


WORK_FOLDERS = ['Ages', 'AssetRefs', 'Databin', 'Prefab_Characters', 'Thanos']


def required_paths(skins):
    paths = []
    heroes = []
    for s in skins:
        if s[:3] not in heroes:
            heroes.append(s[:3])
    paths.append(res_path(*COMMON_REL.split('/')[1:]) if False else res_path(*COMMON_REL.split('/')))
    for h in heroes:
        paths.append(res_path(*ACTIONS_REL.format(h=h).split('/')))
        paths.append(res_path(*INFOS_REL.format(h=h).split('/')))
        found, fname = find_assetref(h)
        paths.append(found if found else res_path('AssetRefs', 'Hero', f'{h}_AssetRef.bytes'))
    paths.append(res_path('Databin', DBC, 'Actor', 'heroSkin.bytes'))
    paths.append(res_path('Databin', DBC, 'Shop', 'HeroSkinShop.bytes'))
    return paths


def display_rel(path):
    root = getResourcesDir()
    if os.path.normpath(path) == os.path.normpath(root):
        return open_resources_dir
    if os.path.normpath(path) == os.path.normpath(getTaskDir()):
        return open_task_dir
    if os.path.normpath(path).startswith(os.path.normpath(root)):
        return os.path.relpath(path, root).replace(os.sep, '/')
    return os.path.relpath(path, getBaseDir()).replace(os.sep, '/')


def validate_path(pathlists):
    missing = []
    for path in pathlists:
        if not os.path.exists(path):
            missing.append(path)
            continue
        saturn_info(f'Checking path {colors.RESET}>> {colors.DARK_GRAY}' + display_rel(path))
    return missing


def error_detection(missing):
    print_banner()
    print('')
    for path in missing:
        saturn_error('Path does not exist', display_rel(path))
    print('')
    saturn_info('Are you missing or incomplete any files?')
    saturn_info('Please go and check it first', getResourcesDir())
    time.sleep(1.5)
    input()
    saturn_exit()


def clean_work_files():
    for folder in WORK_FOLDERS:
        root = work_path(folder)
        if not os.path.isdir(root):
            continue
        for cur, dirs, files in os.walk(root):
            for f in files:
                full = os.path.join(cur, f)
                if not is_edited(full):
                    try:
                        os.remove(full)
                    except OSError:
                        pass
        clean_empty_directories(root)
        if os.path.isdir(root) and not os.listdir(root):
            os.rmdir(root)


def createPackage(packageName):
    thanos_prune()
    clean_work_files()
    folders = [f for f in WORK_FOLDERS if os.path.isdir(work_path(f))]
    zip_path = work_path(f'{packageName}.zip')
    if not folders:
        saturn_warn('Nothing was modified, no package created')
        return None
    with zipfile.ZipFile(zip_path, 'w', compression=zipfile.ZIP_DEFLATED) as z:
        for folder in folders:
            root = work_path(folder)
            for cur, dirs, files in os.walk(root):
                for f in sorted(files):
                    full = os.path.join(cur, f)
                    z.write(full, os.path.relpath(full, getBaseDir()))
    for folder in folders:
        shutil.rmtree(work_path(folder), ignore_errors=True)
    saturn_info(f'Package created {colors.RESET}>> {colors.DARK_GRAY}{os.path.basename(zip_path)}')
    return zip_path


def cleanTask():
    __prompt = str(input(f'{colors.LIGHT_GRAY}[{colors.GREEN}PROMPT {colors.LIGHT_GRAY}] {colors.DARK_GRAY}Clean TASK (y / n) : '))
    print(colors.RESET, end='')
    if __prompt.lower() in ['y']:
        for j in os.listdir(getTaskDir()):
            full = os.path.join(getTaskDir(), j)
            if os.path.isfile(full):
                os.remove(full)


def run_stage(title, func, *args):
    try:
        func(*args)
    except Exception as e:
        saturn_error(f'{title} failed ({e})')


def main():
    time.sleep(1.5)
    print_banner()
    print('')
    print('')
    time.sleep(1.5)
    if not os.path.isdir(getResourcesDir()):
        os.makedirs(getResourcesDir(), exist_ok=True)
    if not os.path.isdir(getTaskDir()):
        os.makedirs(getTaskDir(), exist_ok=True)
    skins = get_skins()
    missing = []
    if not skins:
        missing.append(getTaskDir())
        saturn_error('No skin found, put 5-digit jpg/png files in', open_task_dir)
        missing = [getTaskDir()]
    else:
        missing = validate_path([getResourcesDir(), getTaskDir()] + required_paths(skins))
    time.sleep(1.5)
    if missing:
        error_detection(missing)
    print_banner()
    print('')
    sizes = len(skins)
    packageName = package_name_for(skins)
    saturn_info(f'You have {str(sizes)} skin(s), ready to modify')
    saturn_info(f'Package Name: {packageName}')
    print('')
    stime = time.time()
    select_aw_paths(skins)
    run_stage('Ages', stage_ages, skins)
    run_stage('CommonActions', stage_common, skins)
    run_stage('AssetRefs', stage_assetrefs, skins)
    run_stage('Databin', stage_databin, skins)
    run_stage('Model', stage_model, skins)
    run_stage('Thanos', stage_thanos, skins)
    etime = time.time()
    elapsed_time = etime - stime
    unit = 'second (s)'
    createPackage(packageName)
    cleanTask()
    saturn_info(f'Elapsed time: {elapsed_time:.2f} {unit}')
    print()


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print(colors.RESET)
    except SaturnError as e:
        print(e)

