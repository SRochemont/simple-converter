"""Simple unit converter used in TP2 (exercises 2 and 3)."""


def km_vers_m(km):
    """Convert kilometres to metres."""
    return km * 1000


def m_vers_km(m):
    """Convert metres to kilometres."""
    return m / 1000


def m_vers_cm(m):
    """Convert metres to centimetres."""
    return m * 100


def celsius_vers_fahrenheit(celsius):
    """Convert a temperature from Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


if __name__ == "__main__":
    print("2.5 km =", km_vers_m(2.5), "m")
    print("1200 m =", m_vers_km(1200), "km")
    print("1.75 m =", m_vers_cm(1.75), "cm")
    print("20 °C =", celsius_vers_fahrenheit(20), "°F")
