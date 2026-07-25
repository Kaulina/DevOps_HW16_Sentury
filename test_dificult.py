import sentry_sdk

sentry_sdk.init(
    dsn="https://2df3e00eaecc41b6f7dd5bab810704c4@o4511795973652480.ingest.us.sentry.io/4511796144242688",
    traces_sample_rate=1.0
)

sentry_sdk.capture_message("Какое-то сообщение")

try:
    1 / 0
except Exception as e:
    sentry_sdk.capture_exception(e)
