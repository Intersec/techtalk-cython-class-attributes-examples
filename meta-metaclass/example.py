#!/usr/bin/env python3

import greetings

# Direct usage
hello = greetings.Hello()
print(hello.greet())

hello2 = greetings.Hello('you')
print(hello2.greet())

good_morning = greetings.GoodMorning()
print(good_morning.greet())

good_morning2 = greetings.GoodMorning('you')
print(good_morning2.greet())

# Show the type chain
print()
print(f'type(Hello)         = {type(greetings.Hello)}')
print(f'type(type(Hello))   = {type(type(greetings.Hello))}')

# Inheritance works: subclasses share the parent's metaclass
class FriendlyHello(greetings.Hello):
    pass

print()
print(f'type(FriendlyHello) = {type(FriendlyHello)}')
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
Good morning you!

type(Hello)         = <class 'greetings.HelloType'>
type(type(Hello))   = <class 'greetings.GreetMetaType'>

type(FriendlyHello) = <class 'greetings.HelloType'>
Hello World!
Hello you!
"""
