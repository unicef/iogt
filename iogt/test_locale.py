from django.test import TestCase
from wagtail.models import Locale, Site

from home.templatetags.home_tags import translated_home_page_url


class MissingLocaleTests(TestCase):
    def test_unconfigured_language_returns_not_found(self):
        self.assertFalse(Locale.objects.filter(language_code='pt').exists())
        self.assertEqual(self.client.get('/pt/').status_code, 404)
        self.assertEqual(self.client.get('/pt/search/').status_code, 404)

    def test_configured_home_still_loads(self):
        root = Site.objects.get(is_default_site=True).root_page
        self.assertEqual(self.client.get('/{}/'.format(root.locale.language_code)).status_code, 200)

    def test_header_links_to_default_home_when_locale_is_missing(self):
        root = Site.objects.get(is_default_site=True).root_page
        self.assertEqual(translated_home_page_url('pt'), root.url)
        self.assertEqual(translated_home_page_url(root.locale.language_code), root.url)
