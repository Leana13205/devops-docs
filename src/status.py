"""Формирование строки состояния публикации."""


def format_status(version: str, deployed: bool) -> str:
    """Возвращает номер версии и состояние документации."""
    state = "deployed" if deployed else "draft"
    return f"{version}: {state}"
