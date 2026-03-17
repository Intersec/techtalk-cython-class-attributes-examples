#!/usr/bin/env python3

import greetings

# Direct usage works fine
hello = greetings.Hello()
print(hello.greet())

# Now create a Python subclass of Hello
class FriendlyHello(greetings.Hello):
    pass

# Show the type chain
print(f'type(Hello)         = {type(greetings.Hello)}')
print(f'type(FriendlyHello) = {type(FriendlyHello)}')

# FriendlyHello is a new GreetType instance, but its sentence is NULL
# because it was never set. Calling greet() will crash with a segfault
# because it tries to decode a NULL pointer.
print('Calling FriendlyHello().greet()...')
friendly = FriendlyHello()
friendly.greet()

"""
Result:
-------
$ ./example.py
Hello World!
type(Hello)         = <class 'greetings.GreetType'>
type(FriendlyHello) = <class 'greetings.GreetType'>
Calling FriendlyHello().greet()...
Segmentation fault (core dumped)
"""
