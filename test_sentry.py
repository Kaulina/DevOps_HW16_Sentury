import sentry_sdk

sentry_sdk.init(
    dsn="https://2eb0b854f892c1b5f75ec10ba009fa33@o4511795973652480.ingest.us.sentry.io/4511796001570816",
    traces_sample_rate=1.0
)

# Генерируем ошибку
division_by_zero = 1 / 0
