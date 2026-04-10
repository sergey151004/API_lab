import requests
from typing import List, Dict, Any


class CountryAPIService:
    BASE_URL = "https://restcountries.com/v3.1"

    @staticmethod
    def get_all_countries() -> List[Dict[str, Any]]:

        fields = "name,capital,region,subregion,population,flags,currencies,languages,area"
        url = f"{CountryAPIService.BASE_URL}/all?fields={fields}"

        try:
            response = requests.get(url)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"Ошибка при запросе к API: {e}")
            return []

    @staticmethod
    def process_country_data(countries: List[Dict[str, Any]]) -> List[Dict[str, Any]]:

        processed_data = []

        for country in countries:

            name = country.get('name', {}).get('common', 'N/A')


            capital = country.get('capital', ['N/A'])[0] if country.get('capital') else 'N/A'


            region = country.get('region', 'N/A')


            population = country.get('population', 0)
            population_formatted = f"{population:,}".replace(',', ' ')


            currencies = country.get('currencies', {})
            currency_list = []
            for code, info in currencies.items():
                currency_list.append(f"{info.get('name', 'N/A')} ({code})")
            currency_str = ', '.join(currency_list) if currency_list else 'N/A'


            languages = country.get('languages', {})
            language_list = list(languages.values()) if languages else ['N/A']
            languages_str = ', '.join(language_list[:3])  # Показываем максимум 3 языка


            flag_url = country.get('flags', {}).get('png', '')


            area = country.get('area', 0)
            area_formatted = f"{area:,.0f}".replace(',', ' ') if area else 'N/A'

            processed_data.append({
                'name': name,
                'capital': capital,
                'region': region,
                'population': population_formatted,
                'currency': currency_str,
                'languages': languages_str,
                'flag_url': flag_url,
                'area': area_formatted,
            })

        return processed_data