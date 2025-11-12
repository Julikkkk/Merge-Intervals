def merge(intervals):
    if not intervals:
        return []
    
    # 1. Сортируем по началу
    intervals.sort(key=lambda x: x[0])
    
    result = [intervals[0]]  # Первый интервал
    
    for current in intervals[1:]:
        last = result[-1]  # Последний объединённый интервал
        
        # Если пересекаются (включая касание)
        if last[1] >= current[0]:
            # Обновляем конец: максимум из двух
            last[1] = max(last[1], current[1])
        else:
            # Не пересекаются — добавляем новый
            result.append(current)
    
    return result
