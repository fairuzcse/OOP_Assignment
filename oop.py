class Database:
    _connections = {}

    def __new__(cls, host, port):
        key = (cls, host, port)
        if key not in cls._connections:
            instance = super().__new__(cls)
            cls._connections[key] = instance
        return cls._connections[key]

    def __init__(self, host, port):
        if not hasattr(self, "initialized"):
            self.host = host
            self.port = port
            self.initialized = True

    def server_location(self):
        """Return (host, port) for debugging/info."""
        return (self.host, self.port)

    def connect(self):
        raise NotImplementedError


class OrdersDB(Database):  # PostgreSQL
    def connect(self):
        print(f"Connecting to Orders database at {self.host}:{self.port}...")


class CacheDB(Database):   # Redis
    def connect(self):
        print(f"Connecting to Cache database at {self.host}:{self.port}...")


class AnalyticsDB(Database):  # Elasticsearch
    def connect(self):
        print(
            f"Connecting to Analytics database at {self.host}:{self.port}...")


if __name__ == "__main__":
    orders = OrdersDB("orders.local", 5432)
    cache = CacheDB("cache.local", 6379)
    analytics = AnalyticsDB("analytics.local", 9200)

    orders.connect()      # -> Connecting to Orders database...
    cache.connect()       # -> Connecting to Cache database...
    analytics.connect()   # -> Connecting to Analytics database...

    orders_again = OrdersDB("orders.local", 5432)
    print(orders is orders_again)  # True → same connection reused

    orders_alt = OrdersDB("orders.local", 6432)
    print(orders is orders_alt)    # False → different key

    print("Orders server:", orders.server_location())
    print("Cache server:", cache.server_location())
    print("Analytics server:", analytics.server_location())
