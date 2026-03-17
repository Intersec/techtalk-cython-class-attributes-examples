#!/usr/bin/env python3

import greetings

# Direct usage works fine
hello = greetings.Hello()
print(hello.greet())

hello2 = greetings.Hello('you')
print(hello2.greet())

good_morning = greetings.GoodMorning()
print(good_morning.greet())

# Now create a Python subclass of Hello -- this works with MRO walk
class FriendlyHello(greetings.Hello):
    pass

friendly = FriendlyHello()
print(friendly.greet())

friendly2 = FriendlyHello('you')
print(friendly2.greet())

"""
Result:
-------
$ ./example.py
Hello World!
Hello you!
Good morning World!
Hello World!
Hello you!
"""
