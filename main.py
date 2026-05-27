from app.prices import refresh_metal_prices


def start_backend():
    refresh_metal_prices()
    print("Backend started. Metal prices loaded.")


if __name__ == "__main__":
    start_backend()