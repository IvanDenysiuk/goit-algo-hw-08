import heapq
from typing import List, Tuple

def min_cable_connection_cost(cables: List[int]) -> Tuple[int, List[str]]:
    """
    Знаходить мінімальну вартість з'єднання кабелів та порядок з'єднань.
    
    Алгоритм:
    1. Поміщаємо всі довжини кабелів у мінімальну купу
    2. На кожному кроці витягуємо два найкоротші кабелі
    3. З'єднуємо їх (витрати = сума довжин)
    4. Поміщаємо новий кабель назад у купу
    5. Повторюємо до тих пір, поки не залишиться один кабель
    
    Args:
        cables: список довжин кабелів
    
    Returns:
        tuple: (загальна вартість, список операцій з'єднання)
    """
    if len(cables) <= 1:
        return 0, []
    
    # Створюємо мінімальну купу з довжин кабелів
    heap = cables.copy()
    heapq.heapify(heap)
    
    total_cost = 0
    operations = []
    
    # Поки у купі більше одного елемента
    while len(heap) > 1:
        # Витягуємо два найменші кабелі
        cable1 = heapq.heappop(heap)
        cable2 = heapq.heappop(heap)
        
        # Вартість з'єднання цих двох кабелів
        connection_cost = cable1 + cable2
        total_cost += connection_cost
        
        # Записуємо операцію
        operations.append(f"З'єднати кабелі довжиною {cable1} та {cable2}, витрати: {connection_cost}")
        
        # Поміщаємо новий об'єднаний кабель назад у купу
        heapq.heappush(heap, connection_cost)
    
    return total_cost, operations

def min_cable_connection_cost_detailed(cables: List[int]) -> dict:
    """
    Розширена версія з детальною інформацією про процес.
    
    Args:
        cables: список довжин кабелів
    
    Returns:
        dict: детальна інформація про розв'язок
    """
    if len(cables) <= 1:
        return {
            "total_cost": 0,
            "operations": [],
            "steps": [],
            "original_cables": cables
        }
    
    heap = cables.copy()
    heapq.heapify(heap)
    
    total_cost = 0
    operations = []
    steps = []
    step_number = 1
    
    print(f"Початкові кабелі: {cables}")
    print(f"Початкова купа: {sorted(heap)}")
    print("-" * 50)
    
    while len(heap) > 1:
        # Стан купи перед операцією
        heap_before = heap.copy()
        
        # Витягуємо два найменші кабелі
        cable1 = heapq.heappop(heap)
        cable2 = heapq.heappop(heap)
        
        # Вартість з'єднання
        connection_cost = cable1 + cable2
        total_cost += connection_cost
        
        # Додаємо новий кабель
        heapq.heappush(heap, connection_cost)
        
        # Записуємо інформацію про крок
        step_info = {
            "step": step_number,
            "heap_before": sorted(heap_before),
            "cables_connected": [cable1, cable2],
            "connection_cost": connection_cost,
            "heap_after": sorted(heap),
            "total_cost_so_far": total_cost
        }
        steps.append(step_info)
        
        operation = f"Крок {step_number}: З'єднати {cable1} + {cable2} = {connection_cost}"
        operations.append(operation)
        
        print(f"Крок {step_number}:")
        print(f"  Купа до операції: {sorted(heap_before)}")
        print(f"  З'єднуємо кабелі: {cable1} + {cable2} = {connection_cost}")
        print(f"  Купа після операції: {sorted(heap)}")
        print(f"  Витрати на цьому кроці: {connection_cost}")
        print(f"  Загальні витрати: {total_cost}")
        print()
        
        step_number += 1
    
    return {
        "total_cost": total_cost,
        "operations": operations,
        "steps": steps,
        "original_cables": cables,
        "final_cable_length": heap[0]
    }

def demonstrate_greedy_optimality():
    """
    Демонструє, чому жадібний алгоритм дає оптимальний результат.
    """
    print("=== Демонстрація оптимальності жадібного підходу ===")
    print()
    
    # Приклад, де неправильний порядок призводить до більших витрат
    cables = [4, 3, 2, 6]
    print(f"Кабелі: {cables}")
    print()
    
    # Оптимальний підхід (завжди найменші)
    print("ОПТИМАЛЬНИЙ ПІДХІД (завжди з'єднуємо найкоротші):")
    result_optimal = min_cable_connection_cost_detailed(cables)
    
    print(f"Загальна вартість: {result_optimal['total_cost']}")
    print()
    
    # Неоптимальний підхід для порівняння
    print("НЕОПТИМАЛЬНИЙ ПІДХІД (з'єднуємо 6+4 спочатку):")
    print("Крок 1: З'єднати 6 + 4 = 10, витрати: 10")
    print("Крок 2: З'єднати 3 + 2 = 5, витрати: 5") 
    print("Крок 3: З'єднати 10 + 5 = 15, витрати: 15")
    print("Загальна вартість: 10 + 5 + 15 = 30")
    print()
    print(f"Різниця: {30 - result_optimal['total_cost']} (оптимальний підхід кращий)")

# Тестові приклади
def test_examples():
    print("=== ТЕСТОВІ ПРИКЛАДИ ===")
    print()
    
    # Тест 1
    cables1 = [4, 3, 2, 6]
    cost1, ops1 = min_cable_connection_cost(cables1)
    print(f"Приклад 1: {cables1}")
    print(f"Мінімальна вартість: {cost1}")
    print("Операції:")
    for op in ops1:
        print(f"  {op}")
    print()
    
    # Тест 2
    cables2 = [20, 4, 8, 2]
    cost2, ops2 = min_cable_connection_cost(cables2)
    print(f"Приклад 2: {cables2}")
    print(f"Мінімальна вартість: {cost2}")
    print("Операції:")
    for op in ops2:
        print(f"  {op}")
    print()
    
    # Тест 3
    cables3 = [1, 2, 3, 4, 5]
    cost3, ops3 = min_cable_connection_cost(cables3)
    print(f"Приклад 3: {cables3}")
    print(f"Мінімальна вартість: {cost3}")
    print("Операції:")
    for op in ops3:
        print(f"  {op}")
    print()

def analyze_time_complexity():
    """
    Аналіз часової та просторової складності алгоритму.
    """
    print("=== АНАЛІЗ СКЛАДНОСТІ ===")
    print()
    print("Часова складність:")
    print("- Створення купи: O(n)")
    print("- Кожна операція heappop: O(log n)")  
    print("- Кожна операція heappush: O(log n)")
    print("- Кількість ітерацій: n-1")
    print("- Загальна: O(n log n)")
    print()
    print("Просторова складність:")
    print("- Купа: O(n)")
    print("- Додаткові змінні: O(1)")
    print("- Загальна: O(n)")
    print()
    print("Чому це оптимально:")
    print("1. Жадібний вибір: завжди з'єднуємо найкоротші кабелі")
    print("2. Коротші кабелі беруть участь у більшій кількості з'єднань")
    print("3. Мінімізуємо 'вагу' кожного кабеля у загальній сумі")

if __name__ == "__main__":
    # Запуск тестів
    test_examples()
    print("=" * 60)
    
    # Детальний розбір одного прикладу
    print("\n=== ДЕТАЛЬНИЙ РОЗБІР ===")
    cables = [4, 3, 2, 6]
    min_cable_connection_cost_detailed(cables)
    
    print("=" * 60)
    demonstrate_greedy_optimality()
    
    print("=" * 60)
    analyze_time_complexity()