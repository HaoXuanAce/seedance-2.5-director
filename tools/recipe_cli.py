#!/usr/bin/env python3
"""Search and recommend recipes from library/recipes.json."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LIBRARY = ROOT / "library" / "recipes.json"

KEYWORDS = {
    "ecommerce": ("电商", "产品", "广告", "商品", "带货"),
    "beauty": ("美妆", "护肤", "精华", "口红", "面霜"),
    "food": ("食品", "餐厅", "探店", "饮料", "咖啡", "美食"),
    "consumer-electronics": ("手机", "耳机", "3c", "数码", "科技产品"),
    "automotive": ("汽车", "轿车", "车辆", "车", "摩托"),
    "real-estate": ("房产", "样板间", "建筑", "室内", "楼盘"),
    "travel": ("文旅", "旅行", "城市", "景区", "风光"),
    "heritage": ("非遗", "工艺", "传承", "手工"),
    "narrative": ("短剧", "剧情", "对话", "争吵", "告别"),
    "music-video": ("mv", "音乐", "舞蹈", "卡点"),
    "game": ("游戏", "角色", "武器", "过场", "法术"),
    "sports": ("运动", "跑步", "健身", "户外"),
    "pet": ("宠物", "猫", "狗", "亲子", "家庭"),
    "industrial": ("工业", "工厂", "机械", "设备", "b2b"),
    "luxury": ("珠宝", "腕表", "奢侈", "戒指"),
    "documentary": ("纪录片", "采访", "人物故事"),
    "social": ("小红书", "抖音", "视频号", "种草", "口播"),
    "live-commerce": ("直播", "带货", "讲解", "价格", "优惠"),
    "corporate": ("企业", "公司", "雇主", "招聘", "品牌片", "研发"),
    "medical": ("医疗", "医学", "健康", "器械", "患者", "科普"),
    "toys": ("玩具", "积木", "开箱", "儿童", "亲子"),
    "agriculture": ("农业", "农产品", "茶叶", "果园", "溯源", "乡村"),
    "festival": ("节日", "春节", "中秋", "礼盒", "年货", "节庆"),
    "loop": ("循环", "无缝", "loop"),
    "editing": ("编辑", "替换", "修改", "局部"),
    "extension": ("延长", "续写", "继续"),
    "preproduction": ("分镜", "故事板", "storyboard", "白模"),
}


def load_library(path: Path = LIBRARY) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def searchable_text(recipe: dict) -> str:
    values = [recipe.get("id", ""), recipe.get("title", ""), recipe.get("category", ""), recipe.get("task", "")]
    values.extend(recipe.get("risk_tags", []))
    return " ".join(str(value) for value in values).lower()


def filter_recipes(recipes: list[dict], query: str = "", category: str = "", task: str = "", aspect: str = "") -> list[dict]:
    terms = [term.lower() for term in re.split(r"\s+", query.strip()) if term]
    result = []
    for recipe in recipes:
        haystack = searchable_text(recipe)
        if terms and not all(term in haystack for term in terms):
            continue
        if category and recipe.get("category") != category:
            continue
        if task and recipe.get("task") != task:
            continue
        if aspect and recipe.get("aspect_ratio") != aspect:
            continue
        result.append(recipe)
    return result


def recommend(recipes: list[dict], query: str, duration: int | None = None, aspect: str = "") -> list[tuple[int, dict]]:
    normalized = query.lower()
    scored = []
    for recipe in recipes:
        score = 0
        haystack = searchable_text(recipe)
        for term in re.split(r"[\s，。！？、,;；]+", normalized):
            if term and term in haystack:
                score += 3
        for category, words in KEYWORDS.items():
            matched = sum(word in normalized for word in words)
            if matched and recipe.get("category") == category:
                score += 5 * matched
        recipe_duration = recipe.get("duration_seconds")
        if duration is not None and isinstance(recipe_duration, int) and recipe_duration > 0:
            difference = abs(recipe_duration - duration)
            score += max(0, 5 - difference // 3)
        if aspect and recipe.get("aspect_ratio") == aspect:
            score += 3
        if score:
            scored.append((score, recipe))
    return sorted(scored, key=lambda item: (-item[0], item[1]["id"]))


def print_table(recipes: list[dict]) -> None:
    if not recipes:
        print("没有找到匹配配方。")
        return
    print(f"{'ID':<31} {'分类':<20} {'时长':<7} {'画幅':<9} 标题")
    print("-" * 94)
    for recipe in recipes:
        duration = recipe.get("duration_seconds")
        duration_text = "自适应" if duration in (None, -1) else f"{duration}s"
        print(f"{recipe['id']:<31} {recipe['category']:<20} {duration_text:<7} {recipe['aspect_ratio']:<9} {recipe['title']}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="搜索 Seedance 2.5 Director 配方库")
    parser.add_argument("--json", action="store_true", dest="as_json", help="输出JSON")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("list", help="列出全部配方")
    search = sub.add_parser("search", help="按文本和字段筛选")
    search.add_argument("query", nargs="?", default="")
    search.add_argument("--category", default="")
    search.add_argument("--task", default="")
    search.add_argument("--aspect", default="")

    show = sub.add_parser("show", help="显示一条配方详情")
    show.add_argument("recipe_id")

    suggest = sub.add_parser("recommend", help="根据自然语言推荐配方")
    suggest.add_argument("query")
    suggest.add_argument("--duration", type=int)
    suggest.add_argument("--aspect", default="")
    suggest.add_argument("--limit", type=int, default=5)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    recipes = load_library().get("recipes", [])

    if args.command == "list":
        result = recipes
    elif args.command == "search":
        result = filter_recipes(recipes, args.query, args.category, args.task, args.aspect)
    elif args.command == "show":
        matches = [recipe for recipe in recipes if recipe.get("id") == args.recipe_id]
        if not matches:
            print(f"error: 找不到配方 {args.recipe_id}", file=sys.stderr)
            return 1
        recipe = matches[0]
        if args.as_json:
            print(json.dumps(recipe, ensure_ascii=False, indent=2))
        else:
            print(f"{recipe['title']} ({recipe['id']})")
            print(f"分类/任务: {recipe['category']} / {recipe['task']}")
            print(f"时长/画幅: {recipe.get('duration_seconds')} / {recipe['aspect_ratio']}")
            print(f"模板: {recipe['template']}")
            print(f"案例: {recipe.get('example') or '暂无'}")
            print(f"必需素材: {', '.join(recipe.get('required_assets', [])) or '无'}")
            print(f"风险: {', '.join(recipe.get('risk_tags', [])) or '无'}")
        return 0
    else:
        ranked = recommend(recipes, args.query, args.duration, args.aspect)[:max(1, args.limit)]
        if args.as_json:
            print(json.dumps([{"score": score, **recipe} for score, recipe in ranked], ensure_ascii=False, indent=2))
        else:
            if not ranked:
                print("没有找到明确匹配。尝试使用 `list` 或更换关键词。")
                return 1
            print("推荐配方：")
            for index, (score, recipe) in enumerate(ranked, 1):
                print(f"{index}. [{score:02d}] {recipe['title']} — {recipe['id']} ({recipe['template']})")
        return 0

    if args.as_json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print_table(result)
    return 0 if result else 1


if __name__ == "__main__":
    raise SystemExit(main())
