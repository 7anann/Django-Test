from django.apps import AppConfig


class TestappConfig(AppConfig):
    name = "testApp"

    def ready(self):
        import testApp.signals
