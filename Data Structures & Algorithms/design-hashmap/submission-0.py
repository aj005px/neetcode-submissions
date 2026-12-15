class MyHashMap:

    def __init__(self):
        self.m = {}

    def put(self, key: int, value: int) -> None:
        self.m[key] = value

    def get(self, key: int) -> int:
        return self.m.get(key, -1)

    def remove(self, key: int) -> None:
        self.m.pop(key, None)