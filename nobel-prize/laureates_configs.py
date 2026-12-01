from json_dict_processing import create_processor
from prizes_configs import prize_processor


def process_year(year_string):
    """Извлечь год из даты, даже если месяц или день неизвестны."""
    if not isinstance(year_string, str):
        return None
    year = year_string.split('-', 1)[0]
    if len(year) != 4 or not year.isdecimal():
        return None
    return int(year) or None


CONFIG_PERSON = {
    'id': ['id'],
    'name': ['knownName', 'en'],
    'gender': ['gender'],
    'birth_year': (['birth', 'date'], process_year),
    'country_birth': ['birth', 'place', 'country', 'en'],
    'country_now': ['birth', 'place', 'countryNow', 'en'],
    'prizes_relevant': (['nobelPrizes'], prize_processor()),
}

CONFIG_ORG = {
    'id': ['id'],
    'name': ['orgName', 'en'],
    'founded_year': (['founded', 'date'], process_year),
    'country_founded': ['founded', 'place', 'country', 'en'],
    'country_now': ['founded', 'place', 'countryNow', 'en'],
    'prizes_relevant': (['nobelPrizes'], prize_processor()),
}


def person_processor():
    """Вернуть обработчик записи о человеке."""
    return create_processor(CONFIG_PERSON)


def org_processor():
    """Вернуть обработчик записи об организации."""
    return create_processor(CONFIG_ORG)


process_persons = person_processor()
process_orgs = org_processor()
