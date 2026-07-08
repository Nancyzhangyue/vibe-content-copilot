# -*- coding: utf-8 -*-
"""为 16 篇赛道帖补充 time_investment 字段。"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POSTS = ROOT / "data" / "posts"

TIME_DATA = {
    "D-01": {
        "weekly_hours": "4-6",
        "ramp_weeks": "2-3",
        "level": "中",
        "sunk_cost": "每篇需拍 3-9 套 OOTD 并写图注，前期整理衣橱约 2-3 小时",
    },
    "D-02": {
        "weekly_hours": "3-5",
        "ramp_weeks": "2-3",
        "level": "中",
        "sunk_cost": "需单品实拍 + 公式拆解，单篇约 2-3 小时",
    },
    "D-03": {
        "weekly_hours": "3-5",
        "ramp_weeks": "2",
        "level": "中",
        "sunk_cost": "通勤场景拍摄 + 文案，单篇约 2-3 小时",
    },
    "D-04": {
        "weekly_hours": "3-5",
        "ramp_weeks": "3-4",
        "level": "中",
        "sunk_cost": "深度种草需试用选品 + 对比测评，前期选品耗时",
    },
    "G-01": {
        "weekly_hours": "2-3",
        "ramp_weeks": "1",
        "level": "低",
        "sunk_cost": "写 1-2 篇攻略帖即可验证方向，单篇约 1-2 小时",
    },
    "G-02": {
        "weekly_hours": "2-3",
        "ramp_weeks": "1",
        "level": "低",
        "sunk_cost": "标题拆解 + 仿写练习，单篇约 1-2 小时",
    },
    "G-03": {
        "weekly_hours": "2-3",
        "ramp_weeks": "1-2",
        "level": "低",
        "sunk_cost": "避坑清单整理即可，单篇约 1-2 小时",
    },
    "G-04": {
        "weekly_hours": "4-6",
        "ramp_weeks": "2-4",
        "level": "中",
        "sunk_cost": "需拆解对标账号 + 总结方法论，单篇约 3-4 小时",
    },
    "E-01": {
        "weekly_hours": "2-4",
        "ramp_weeks": "1-2",
        "level": "低",
        "sunk_cost": "情绪随笔写作，单篇约 1-2 小时，无需额外设备",
    },
    "E-02": {
        "weekly_hours": "2-4",
        "ramp_weeks": "1-2",
        "level": "低",
        "sunk_cost": "破防叙事需真实素材，单篇约 1-2 小时",
    },
    "E-03": {
        "weekly_hours": "2-3",
        "ramp_weeks": "1",
        "level": "低",
        "sunk_cost": "写给同类人短帖，单篇约 1 小时",
    },
    "E-04": {
        "weekly_hours": "2-3",
        "ramp_weeks": "1-2",
        "level": "低",
        "sunk_cost": "观点输出帖，单篇约 1-2 小时",
    },
    "S-01": {
        "weekly_hours": "5-8",
        "ramp_weeks": "3-4",
        "level": "高",
        "sunk_cost": "需跟练剪辑并截图步骤，单篇约 4-5 小时",
    },
    "S-02": {
        "weekly_hours": "6-10",
        "ramp_weeks": "4-6",
        "level": "高",
        "sunk_cost": "学习路径需持续跟练 + 资源整理，前期投入大",
    },
    "S-03": {
        "weekly_hours": "3-5",
        "ramp_weeks": "2",
        "level": "中",
        "sunk_cost": "AI 工具实测 + 步骤截图，单篇约 2-3 小时",
    },
    "S-04": {
        "weekly_hours": "5-8",
        "ramp_weeks": "4-8",
        "level": "高",
        "sunk_cost": "英语方法论需长期积累素材与练习记录",
    },
}


def main():
    for pid, ti in TIME_DATA.items():
        path = POSTS / f"{pid}.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["time_investment"] = ti
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"{pid} OK")


if __name__ == "__main__":
    main()
