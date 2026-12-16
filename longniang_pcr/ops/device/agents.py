"""按需获取固定版本的设备端程序。下载失败时由输入层选择下一个后端。"""
from __future__ import annotations

import hashlib
import tempfile
import urllib.request
from pathlib import Path

from longniang_pcr import paths

REVISION = "98ab62be141ccaf25495f1ad6c50c9056af6542e"
BASE = f"https://raw.githubusercontent.com/MaaAssistantArknights/MaaAssistantArknights/{REVISION}/resource/minitouch"
SHA256 = {
    "arm64-v8a": "a92b6ee71c7f795745e199153b91a5a8115becfc9fe107b1dc043f9ace6ee5bd",
    "armeabi": "d26b8be354a2bafed3b1f0a0baa2393f78f3474ed1ac9c8fca13cb6c20680a3d",
    "armeabi-v7a": "34ddf634524fec1c5c94a9ef5edbbdaed057bec2cebf6b1d392fe7895411c84e",
    "maatouch": "4ea8590cd0349ce900f39ab16ef3751dad2356286b465b4293f80f9858c995d0",
    "x86": "a97aa601a4b11147ca543563e827c2e69c60136ee55c8dfa4ecd420b025ca508",
    "x86_64": "31aa8eb22f78f3ee4ce47ac7315847009f0e8eefa0f694c6a96d9bcced219013",
}


def program(abi: str) -> Path:
    if abi not in SHA256:
        raise ValueError(f"不支持的触控组件 {abi!r}")
    folder = paths.runtime_dir() / "touch" / REVISION / abi
    path = folder / "minitouch"
    if path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest() == SHA256[abi]:
        return path
    with urllib.request.urlopen(f"{BASE}/{abi}/minitouch", timeout=8) as response:
        data = response.read(1 << 20)
    if hashlib.sha256(data).hexdigest() != SHA256[abi]:
        raise ValueError(f"{abi} 触控程序校验失败")
    folder.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=folder, delete=False) as out:
        tmp = Path(out.name)
        out.write(data)
    try:
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)
    return path
