# cython: language_level=3

cdef class Hello:
    cdef str name

    def __init__(self, name: str = 'World'):
        self.name = name

    def greet(self) -> str:
        return f'Hello {self.name}!'
