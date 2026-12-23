class QuoteService:
    def __init__(self, tariffs):
        self.tariffs = tariffs
        self._recent = {}

    def quote(self, zone, weight, service):
        key = (self.tariffs.version, zone, weight, service)
        if key not in self._recent:
            self._recent[key] = self.tariffs.calculate(zone, weight, service)
        return self._recent[key]

    def refresh(self):
        self._recent.clear()
