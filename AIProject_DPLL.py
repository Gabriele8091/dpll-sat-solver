from AIProject_Functions import *

def DPLL(c,s,m):

    status=CheckFormule(c,m)

    if status==True:
        return True
    if status==False:
        return False

    P=dict()

    P=FindPureSymbol(s,c,m)
    if P:
        s1=s.copy()
        s1.remove(next(iter(P.keys())))
        newm=m.copy()
        newm.update(P)
        return DPLL(c,s1,newm)


    P=FindUnitClause(s,c,m)
    if P:
        s1=s.copy()
        s1.remove(next(iter(P.keys())))
        newm=m.copy()
        newm.update(P)
        return DPLL(c,s1,newm)

    P,notP =FindCorrectSymbol(s)
    s1=s.copy()
    s1.remove(next(iter(P.keys())))
    newm=m.copy()
    newm.update(P)
    m1=m.copy()
    m1.update(notP)

    return DPLL(c,s1,newm) or DPLL(c,s1,m1)




def DPLL_Satisfiable(formule):
    clauses=formule.clauses
    symbols=formule.symbols
    model=dict()
    return  DPLL(clauses,symbols,model)


