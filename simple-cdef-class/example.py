#!/usr/bin/env python3

import greetings

hello = greetings.Hello()
print(hello.greet())

hello2 = greetings.Hello('you')
print(hello2.greet())

"""
Result:
-------
$ ./example.py
Hello World!
Hello you!
"""
