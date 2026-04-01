import urllib.request
import urllib.parse


def get_weather(location: str) -> str:
    '''
    fetches weather related information from the provided location
    Args:
    location(str):the city of the location name(eg: "new york", "london")
    Return:
    str: concise weather info for the location
    '''
    try:
        encoded = urllib.parse.quote(location)
        url = f"https://wttr.in/{encoded}?format=3"
        with urllib.request.urlopen(url) as response:
            result = response.read().decode('utf-8').strip()
            return result
    except Exception as e:
        return f"Error: {e}"


