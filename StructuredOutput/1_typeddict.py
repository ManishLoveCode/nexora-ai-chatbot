from typing import TypedDict

class Person(TypedDict):
    name: str
    age: int

new_person: Person = {'name': 'abc', 'age': 24}
print('with exiting type', new_person)

# TypedDict in problem is it can be use with other data type without throwing error
new_person: Person = {'name': 'abc', 'age': '24'}
print('with string', new_person)