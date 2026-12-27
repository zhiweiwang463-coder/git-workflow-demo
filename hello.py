#!/usr/bin/env python3
"""A tiny demo project for the Git workflow exercise."""


def greet(name: str) -> str:
    """Return a greeting for the given name."""
    return f"Hello, {name}!"


def farewell(name: str) -> str:
    """Return a farewell for the given name."""
    return f"Goodbye, {name}!"


if __name__ == "__main__":
    print(greet("world"))
    print(farewell("world"))
