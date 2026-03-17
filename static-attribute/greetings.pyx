# cython: language_level=3

cdef extern from "greetings.h":
    ctypedef struct greeting_class:
        const char *name
        const char *sentence
    cdef const greeting_class greetings[]

cdef const char *_hello_sentence = greetings[0].sentence

cdef class Hello:
    cdef str name

    def __init__(self, name: str = 'World'):
        self.name = name

    def greet(self) -> str:
        return f'{_hello_sentence.decode("utf-8")} {self.name}!'


cdef const char *_good_morning_sentence = greetings[1].sentence

cdef class GoodMorning:
    cdef str name

    def __init__(self, name: str = 'World'):
        self.name = name

    def greet(self) -> str:
        return f'{_good_morning_sentence.decode("utf-8")} {self.name}!'
