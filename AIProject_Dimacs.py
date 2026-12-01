import os
import time

class Formule:
    def __init__(self,symbols,clauses):
        self.symbols=symbols
        self.clauses=clauses
        # Symbols is an array of integer, Clauses is an array  of dictionaries made by integers as key and values as pos/neg, Model is an array of dictionaries made by integers and boolean


def Dimacs_reader(filepath):
    clauses=[]
    symbols=[]
    num_var=0
    with open(filepath, 'r') as f: #opens the file in reading mode providing the correct managemant
        for line in f:
            line=line.strip() #remove spaces
            if not line or line.startswith('c') or line.startswith('%') or line.startswith('0'):
                continue
            if line.startswith('p'):
                parts=line.split()
                num_var= int(parts[2])
                continue

            literals = list(map(int, line.split()))# create a list of integers based on the value in the string

            if not literals:
                continue

            if literals[-1] == 0:# 0 is the end of the clause
                literals.pop()


            current_clause = {}
            for lit in literals:
                val = abs(lit)
                current_clause[val] = True if lit>0  else False
            clauses.append(current_clause)

    symbols = list(range(1, num_var + 1))
    return sorted(symbols), clauses