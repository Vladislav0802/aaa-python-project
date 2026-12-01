from collections import defaultdict


def filter_records(records, predicate):
    """Оставить записи, удовлетворяющие условию."""
    return [record for record in records if predicate(record)]


def group_by_attributes(records, attributes):
    """Собрать записи в группы по сочетанию значений указанных полей."""
    groups = defaultdict(list)
    for record in records:
        key = tuple(record.get(attribute) for attribute in attributes)
        groups[key].append(record)
    return dict(groups)


def aggregate_records(records, aggregations):
    """Применить именованные функции агрегации к записям."""
    return {
        name: aggregate(records) for name, aggregate in aggregations.items()
    }
