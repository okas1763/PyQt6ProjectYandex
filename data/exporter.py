import csv
import os

EXPLOSIVE_DISPLAY_NAMES = {
    "c4": "С4",
    "rocket": "Ракеты",
    "satchel": "Бобовки",
    "explosive_ammo": "Разрывные патроны",
    "grenade": "Гранаты",
}


def format_results_text(results: dict) -> str:
    """Форматирование результатов расчёта рейда в читаемый текст."""
    lines = [
        "РЕЗУЛЬТАТЫ РАСЧЕТА РЕЙДА",
        "=" * 50,
        "",
        "ВЫБРАННЫЕ ПРЕПЯТСТВИЯ:",
    ]
    for obstacle, count in results.get("selected_obstacles", []):
        lines.append(f"• {obstacle.name}: {count} шт.")

    lines.append("")
    lines.append("НЕОБХОДИМАЯ ВЗРЫВЧАТКА:")
    for exp_type, amount in results.get("explosives_needed", {}).items():
        if amount > 0:
            display_name = EXPLOSIVE_DISPLAY_NAMES.get(exp_type, exp_type)
            lines.append(f"• {display_name}: {amount} шт.")

    resources = results.get("resources", {})
    lines.extend([
        "",
        "НЕОБХОДИМЫЕ РЕСУРСЫ:",
        f"• Сера: {resources.get('sulfur', 0):,}",
        f"• Металл: {resources.get('metal', 0):,}",
        f"• Древесный уголь: {resources.get('charcoal', 0):,}",
        "",
        "=" * 50,
        "УДАЧИ В РЕЙДЕ!",
    ])
    return "\n".join(lines)


def resolve_export_path(filename: str, selected_filter: str = "") -> tuple[str, bool]:
    """Определить итоговый путь файла и формат (is_csv) по расширению и выбранному фильтру."""
    lower = filename.lower()
    filter_is_csv = "csv" in (selected_filter or "").lower()

    if lower.endswith(".csv"):
        return filename, True
    if lower.endswith(".txt"):
        return filename, False

    ext = ".csv" if filter_is_csv else ".txt"
    return filename + ext, filter_is_csv


def export_results_to_file(results: dict, filename: str, selected_filter: str = "") -> str:
    """Экспортировать результаты расчёта рейда в .txt или структурированный .csv (UTF-8 BOM)."""
    if not results:
        raise ValueError("Нет данных расчёта для экспорта")

    target_path, is_csv = resolve_export_path(filename, selected_filter)
    parent = os.path.dirname(os.path.abspath(target_path))
    if parent:
        os.makedirs(parent, exist_ok=True)

    if is_csv:
        with open(target_path, "w", encoding="utf-8-sig", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Раздел", "Наименование", "Количество"])
            for obstacle, count in results.get("selected_obstacles", []):
                writer.writerow(["Препятствие", obstacle.name, count])
            for exp_type, amount in results.get("explosives_needed", {}).items():
                if amount > 0:
                    display_name = EXPLOSIVE_DISPLAY_NAMES.get(exp_type, exp_type)
                    writer.writerow(["Взрывчатка", display_name, amount])
            resources = results.get("resources", {})
            writer.writerow(["Ресурсы", "Сера", resources.get("sulfur", 0)])
            writer.writerow(["Ресурсы", "Металл", resources.get("metal", 0)])
            writer.writerow(["Ресурсы", "Древесный уголь", resources.get("charcoal", 0)])
    else:
        with open(target_path, "w", encoding="utf-8") as f:
            f.write(format_results_text(results) + "\n")

    return target_path
