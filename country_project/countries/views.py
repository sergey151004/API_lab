from django.shortcuts import render
from django.views.generic import TemplateView
from .services import CountryAPIService


class CountryListView(TemplateView):
    template_name = 'countries/country_list.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # Получаем данные из API
        api_service = CountryAPIService()
        countries_raw = api_service.get_all_countries()

        # Обрабатываем данные
        countries = api_service.process_country_data(countries_raw)

        # Берем первые 30 стран для отображения (можно изменить количество)
        context['countries'] = countries[:30]
        context['total_countries'] = len(countries_raw)
        context['displayed_countries'] = min(30, len(countries_raw))

        return context


class CountryDetailView(TemplateView):
    template_name = 'countries/country_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        country_name = self.kwargs.get('name')

        # Здесь можно добавить логику для получения детальной информации о стране
        context['country_name'] = country_name

        return context