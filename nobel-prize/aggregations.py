from statistics import mean, median

from dataset_helpers import aggregate_records


def describe(records, attribute):
    """Посчитать статистики поля по известным числовым значениям."""
    values = [
        record[attribute] for record in records
        if record.get(attribute) is not None
    ]
    return aggregate_records(values, {
        'count': len,
        'mean': lambda numbers: mean(numbers) if numbers else None,
        'median': lambda numbers: median(numbers) if numbers else None,
        'max': lambda numbers: max(numbers, default=None),
    })


def top_n(counts, limit):
    """Вернуть лидеров по частоте. При равенстве сортировать по имени."""
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:limit]
