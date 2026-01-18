from random import choice, randint
import scrapper

def get_response(user_input: str) -> str:
    lowered: str = user_input.lower()
    
    if lowered == '':
        return 'Well you\'re awfully silent...'
    elif 'hello' in lowered:
        return 'Hello there!'
    elif 'how are you' in lowered:
        return 'good, thanks!'
    elif 'bye' in lowered:
        return 'See you!'
    elif 'roll dice' in lowered:
        return f'You rolled:{randint(1,6)}'
    elif "scraper" in lowered:
        return "not function yet" in lowered
    else:
        return choice(['I do not understand...','What are you talking about,''DI you mind rephrasing that'])
        