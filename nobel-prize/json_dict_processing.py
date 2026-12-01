def extract_nested_value(obj, keys):
    """Вернуть значение по цепочке ключей или None, если путь отсутствует."""
    for key in keys:
        if not isinstance(obj, dict):
            return None
        obj = obj.get(key)
    return obj


def process_dictionary_with_config(dictionary, config):
    """Собрать плоскую запись по путям и преобразованиям из конфига."""
    result = {}
    for attribute, rule in config.items():
        if isinstance(rule, tuple):
            keys, transform = rule
            value = extract_nested_value(dictionary, keys)
            result[attribute] = transform(value)
        else:
            result[attribute] = extract_nested_value(dictionary, rule)
    return result


def process_list_of_dicts_with_config(list_of_dicts, config):
    """Применить один конфиг к каждой записи списка."""
    return [
        process_dictionary_with_config(dictionary, config)
        for dictionary in (list_of_dicts or [])
    ]


def create_processor(config, list_processor=False):
    """Вернуть обработчик с заданным конфигом."""
    process = (
        process_list_of_dicts_with_config
        if list_processor
        else process_dictionary_with_config
    )

    def processor(data):
        return process(data, config)

    return processor
