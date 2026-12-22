#!/usr/bin/env python3

table = 0

while table <= 10:
    number = 0
    values = []

    while number <= 10:
        values.append(str(table * number))
        number += 1

    print(f"Table of {table}: {' '.join(values)}")
    table += 1
