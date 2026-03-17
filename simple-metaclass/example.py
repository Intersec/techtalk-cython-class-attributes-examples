#!/usr/bin/env python3

import greetings

hello = greetings.Hello()
print(hello.greet())

hello2 = greetings.Hello('you')
print(hello2.greet())

good_morning = greetings.GoodMorning()
print(good_morning.greet())

good_morning2 = greetings.GoodMorning('you')
print(good_morning2.greet())

"""
Result:
-------
$ ./example.py
Hello World!
Hello you!
Good morning World!
Good morning you!
"""
