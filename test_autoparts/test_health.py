from django.test import SimpleTestCase, RequestFactory
from django.urls import reverse
from AutoParts.urls import health_check


class HealthCheckTests(SimpleTestCase):

    def test_health_check_unit(self):
        request = RequestFactory().get('/health/')
        response = health_check(request)
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {"status": "ok"})

    def test_health_check_endpoint(self):
        response = self.client.get(reverse('health_check'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})
