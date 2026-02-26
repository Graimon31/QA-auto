exchange_rates = {"USD": 90, "EUR": 98, "GBP": 115}
currency = input("Введите валюту: ")
if currency in exchange_rates:
    print(exchange_rates[currency])
else:
    exchange_rates.setdefault(currency, None)
    print(exchange_rates)