"""Compatibility for desktop bundles predating the native minute API."""

try:
    import tivelo_backtest.minute as minute_engine
except ModuleNotFoundError as exc:
    if exc.name != "tivelo_backtest.minute":
        raise
    minute_engine = None
