# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 21:56:23 2026

@author: Lina D
"""

rows=[]
sold={}
kinds={}
try:
    with open("snacks.txt", "r") as file:
        for line in file:
            fields=line.strip().split(",")

            name=fields[0]
            snack=fields[1]
            try:
                amount=int(fields[2])
            except ValueError:
                continue
            rows.append([name, snack, amount])

            sold[name]=amount

            if snack not in kinds:
                kinds[snack]=[]
            kinds[snack].append(name)
    print(len(rows))
    print("Sold:", sold)
    print("Kinds:", kinds)
    print(len(kinds["chips"]))
except FileNotFoundError:
    print("File not found.")
    
with open("big.txt", "w") as file:   #b
    for row in rows:
        if row[2]>=3:
            file.write(row[0] +"\n")
