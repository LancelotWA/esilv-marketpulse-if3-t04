"""Interface Dash."""

from dash import Dash

from src.data.provider import load_prices


def create_app(load=load_prices) -> Dash:
    """Construit l'application. `load` peut être remplacé par un faux chargeur dans les tests."""
    raise NotImplementedError


if __name__ == "__main__":
    create_app().run()
