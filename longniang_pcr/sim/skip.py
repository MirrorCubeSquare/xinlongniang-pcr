"""PCRCalculator 模拟不了的角色：判断模块不用他们，热身也不打他们（2026-12-14 用户：「如果没有新的数据就忽略新角色 不要导致卡死」）。

清单在 data/train/v3/不支持.json：「训练更新」把新来的、资料改了的人各试打一场，打不成的记在这里，随新龙娘pcr 的新版本一起发。
格式：{"units": {角色编号: 为什么}, "program": 试打时的模拟程序, "data": 试打时的国服数据, "updated": …}。
文件不在、坏了、是空的：谁都不跳过。以后模拟得了了，训练更新会把他从清单里去掉（文件留着、清单变空，新版本盖掉旧的）。
"""
from __future__ import annotations

import json
from pathlib import Path

SKIP_FILE = Path("data") / "train" / "v3" / "不支持.json"


def load(root: Path | str) -> dict[int, str]:
    """{角色编号: 为什么模拟不了}。"""
    try:
        d = json.loads((Path(root) / SKIP_FILE).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    out: dict[int, str] = {}
    for k, v in ((d.get("units") if isinstance(d, dict) else None) or {}).items():
        try:
            out[int(k)] = str(v)
        except (TypeError, ValueError):
            continue
    return out
