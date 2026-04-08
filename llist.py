from typing import Self


class llist:
    def __init__(self, *values, first=None, rest: Self = None):
        if first != None and rest != None:
            self.first, self.rest = first, rest
        elif len(values) == 0:
            self.rest = None
        else:
            first, *rest = values
            self.first, self.rest = first, llist(*rest)

    @property
    def isEmpty(self):
        return self.rest == None

    @property
    def size(self):
        if self.isEmpty:
            return 0
        return 1 + self.rest.size

    def __len__(self):
        return self.size

    def __getitem__(self, key: int | slice):
        if isinstance(key, slice):
            return llist(
                *[
                    self[i]
                    for i in range(key.start or 0, key.stop or len(self), key.step or 1)
                ]
            )
        else:
            idx = key
            if idx < 0 or idx >= self.size:
                raise IndexError(
                    f"Invalid index '{idx}' for list of size '{self.size}'"
                )
            if idx == 0:
                return self.first
            return self.rest[idx - 1]

    def __setitem__(self, idx: int, value):
        if idx < 0 or idx >= self.size:
            raise IndexError(f"Invalid index '{idx}' for list of size '{self.size}'")
        if idx == 0:
            self.first = value
        else:
            self.rest[idx - 1] = value
        return value

    def __add__(self, other: Self):
        if other.isEmpty:
            return self
        return self.append(other.first) + other.rest

    def __eq__(self, other: Self | list):
        if not isinstance(other, llist | list):
            return NotImplemented
        return len(self) == len(other) and all(
            self[i] == other[i] for i in range(len(self))
        )

    def __str__(self):
        llistStr = "["
        for i in range(self.size):
            llistStr += str(self[i]) + ", "
        if not self.isEmpty:
            llistStr = llistStr[:-2]
        return llistStr + "]"

    def insert(self, idx, value):
        if idx < 0 or idx > self.size:
            raise IndexError(f"Invalid index '{idx} for list of size '{self.size}'")
        if idx == 0:
            if self.isEmpty:
                self.first, self.rest = value, llist()
            else:
                self.first, self.rest = value, llist(first=self.first, rest=self.rest)
        else:
            self.rest.insert(idx - 1, value)
        return self

    def append(self, value):
        self.insert(self.size, value)
        return self

    def swap(self, i, j):
        if i < 0 or j >= self.size or j < 0 or j >= self.size:
            raise IndexError(
                f"Invalid indexes '{i}', '{j}' for list of size '{self.size}'"
            )
        self[i], self[j] = self[j], self[i]
        return (self[j], self[i])
