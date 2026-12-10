"""Формирование строки состояния публикации."""


def format_status(version: str, deployed: bool) -> str:
    """Возвращает номер версии и состояние документации."""
    details = "temporary"
    state = "deployed" if deployed else "draft"
    return f"{version}: {state}"
