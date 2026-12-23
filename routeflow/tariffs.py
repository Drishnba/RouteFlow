class TariffBook:
    def __init__(self):
        self.rates = {"north": 100, "south": 80}
        self.factors = {"standard": 1, "express": 2}
        self.version = 0

    def update(self, zone, rate):
        if zone not in self.rates:
            raise ValueError("unknown zone")
        if not isinstance(rate, int) or isinstance(rate, bool) or rate <= 0:
            raise ValueError("rate must be a positive integer")
        self.rates[zone] = rate
        self.version += 1

    def calculate(self, zone, weight, service):
        try:
            rate = self.rates[zone]
            factor = self.factors[service]
        except KeyError as exc:
            raise ValueError("unknown zone or service") from exc
        return rate * weight * factor
