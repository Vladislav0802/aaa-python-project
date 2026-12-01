def add_attribute(records, attribute, calculate):
    """Добавить вычисляемое поле к копиям записей."""
    return [
        {**record, attribute: calculate(record)}
        for record in records
    ]
