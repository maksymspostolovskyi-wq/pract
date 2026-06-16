from collections import Counter

def analyze_numeric_log(events):
    if not events:
        return {}
        
    total_events = len(events)
    total_sum = sum(events)
    average_value = total_sum / total_events
    
    positive_count = sum(1 for x in events if x > 0)
    negative_count = sum(1 for x in events if x < 0)
    zeros_count = sum(1 for x in events if x == 0)
    
    min_value = min(events)
    max_value = max(events)
    
    return {
        "total_events": total_events,
        "total_sum": total_sum,
        "average_value": round(average_value, 2),
        "positive_count": positive_count,
        "negative_count": negative_count,
        "zeros_count": zeros_count,
        "min_value": min_value,
        "max_value": max_value
    }

def analyze_text_log(text_log):
    if not text_log.strip():
        return {}
    
    lowered_text = text_log.lower()
    
    clean_text = lowered_text.replace(" ", "").replace("\n", "").replace("\r", "")
    char_count = len(clean_text)
    
    word_count = len(lowered_text.split())
    
    lines = [line.strip() for line in lowered_text.strip().split('\n') if line.strip()]
    
    player_lines_count = sum(1 for line in lines if "player" in line)
    enemy_lines_count = sum(1 for line in lines if "enemy" in line)
    
    event_counts = Counter(lines)
    most_frequent_event, _ = event_counts.most_common(1)[0]
    
    return {
        "char_count_no_spaces": char_count,
        "word_count": word_count,
        "player_events_count": player_lines_count,
        "enemy_events_count": enemy_lines_count,
        "most_frequent_event": most_frequent_event
    }

def calculate_char_average(character):
    actions = character.get("actions", [])
    if not actions:
        return 0
    return round(sum(actions) / len(actions), 2)

def find_best_character(characters):
    if not characters:
        return None
    
    best_char = None
    max_score = float('-inf')
    
    for char in characters:
        char_score = sum(char.get("actions", []))
        if char_score > max_score:
            max_score = char_score
            best_char = char
            
    return {
        "name": best_char["name"],
        "score": max_score
    }

def generate_session_report(events, text_log, characters):
    num_analysis = analyze_numeric_log(events)
    text_analysis = analyze_text_log(text_log)
    best_char_info = find_best_character(characters)
    
    report = "=== ПІДСУМКОВИЙ ЗВІТ ІГРОВОЇ СЕСІЇ ===\n\n"
    
    report += "1. АНАЛІЗ ЧИСЛОВОГО ЛОГУ:\n"
    report += f"   - Загальна кількість подій: {num_analysis.get('total_events')}\n"
    report += f"   - Сумарний результат: {num_analysis.get('total_sum')}\n"
    report += f"   - Середнє значення: {num_analysis.get('average_value')}\n"
    report += f"   - Позитивні/Негативні/Нульові події: {num_analysis.get('positive_count')}/{num_analysis.get('negative_count')}/{num_analysis.get('zeros_count')}\n"
    report += f"   - Діапазон значень: від {num_analysis.get('min_value')} до {num_analysis.get('max_value')}\n\n"
    
    report += "2. АНАЛІЗ ТЕКСТОВОГО ЛОГУ:\n"
    report += f"   - Кількість символів (без пробілів): {text_analysis.get('char_count_no_spaces')}\n"
    report += f"   - Кількість слів: {text_analysis.get('word_count')}\n"
    report += f"   - Події гравця: {text_analysis.get('player_events_count')}\n"
    report += f"   - Події ворогів: {text_analysis.get('enemy_events_count')}\n"
    report += f"   - Найчастіша подія: '{text_analysis.get('most_frequent_event')}'\n\n"
    
    report += "3. АНАЛІЗ ПЕРСОНАЖІВ:\n"
    for char in characters:
        avg = calculate_char_average(char)
        report += f"   - {char['name']}: середній результат дій = {avg}\n"
    
    if best_char_info:
        report += f"\n-> НАЙЕФЕКТИВНІШИЙ ПЕРСОНАЖ: {best_char_info['name']} (Рахунок: {best_char_info['score']})\n"
        
    return report

events_data = [15, -8, 0, 30, -12, 5, 0, -3, 20]

text_log_data = """Player1 entered the dungeon.
Player1 attacked the enemy!
Enemy attacked Player1!
Player1 used healing potion.
Player1 defeated the enemy!
Player1 exited the dungeon."""

characters_data = [
    {"name": "Warrior", "actions": [25, -10, 0, 40, -5]},
    {"name": "Mage", "actions": [35, 0, -20, 50]},
    {"name": "Archer", "actions": [20, -5, 15, 0, 10]}
]

final_report = generate_session_report(events_data, text_log_data, characters_data)
print(final_report)