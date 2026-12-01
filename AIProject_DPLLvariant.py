from AIProject_Functionsvariant import *

def DPLL(c,s,m,sc,sv):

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
        return DPLL(c,s1,newm,sc,sv)


    P=FindUnitClause(s,c,m)
    if P:
        s1=s.copy()
        s1.remove(next(iter(P.keys())))
        newm=m.copy()
        newm.update(P)
        return DPLL(c,s1,newm,sc,sv)


    P=FindCorrectSymbol(sc,sv,s)
    s1=s.copy()
    s1.remove(next(iter(P.keys())))
    newm=m.copy()
    newm.update(P)

    m1=m.copy()
    P1=P.copy()
    key=next(iter(P1.keys()))
    P1[key]= not P1[key]
    m1.update(P1)

    return DPLL(c,s1,newm,sc,sv) or DPLL(c,s1,m1,sc,sv)




def DPLL_Satisfiable(formule):
    clauses=formule.clauses
    symbols=formule.symbols
    symbolcount=formule.symbolCount
    symbolvalue=formule.symbolValue
    model=dict()
    return  DPLL(clauses,symbols,model,symbolcount,symbolvalue)