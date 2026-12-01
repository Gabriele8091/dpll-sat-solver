from AIProject_Dimacs import *

def CheckFormule(clauses,model):
    all_satisfied=True
    for clause in clauses:
        not_model=False
        satisfied=False
        for s, value in clause.items():
            if(s in model and ((model[s]==True and value==True) or(model[s]==False and value==False))):
                satisfied=True
                break
            if s not in model :
                not_model=True
        if not satisfied and not_model:
            all_satisfied=False
        elif not satisfied and not not_model:
            return False

    return True if all_satisfied else None

def FindPureSymbol(symbols,clauses,model):
    FilteredClauses=[]
    NewS=symbols.copy()


    for clause in clauses:
        satisfied=False
        for s, value in clause.items():
            if(s in model and ((model[s]==True and value==True) or(model[s]==False and value==False))):
                satisfied=True
                if s in NewS:
                    NewS.remove(s)
                break
            if s in model and s in NewS:
                NewS.remove(s)
        if satisfied==False:
            FilteredClauses.append(clause)


    Pure=NewS.copy()
    PureSymbols=dict.fromkeys(Pure,-1)

    for clause in FilteredClauses:
        for s,value in clause.items():
            if s in PureSymbols:
                if PureSymbols[s]==None:
                    continue
                elif PureSymbols[s]==-1:
                    PureSymbols[s]=value
                elif PureSymbols[s]!= value and PureSymbols[s]!=-1:
                    PureSymbols[s]=None



    if PureSymbols:
        for k,v in PureSymbols.items():
            if v!=-1 and v is not None:
                P={k:v}
                return P
    else:
        P={}
        return P

def FindUnitClause(symbols,clauses,model):
    FilteredClauses=[]
    NewS=symbols.copy()


    for clause in clauses:
        satisfied=False
        for s, value in clause.items():
            if(s in model and((model[s]==True and value==True) or(model[s]==False and value==False))):
                satisfied=True
                if s in NewS:
                    NewS.remove(s)
                break
            if s in model and s in NewS:
                NewS.remove(s)

        if satisfied==False:
            FilteredClauses.append(clause)

    for clause in FilteredClauses:
        count=0
        for s,value in clause.items():
            if s in NewS:
                count+=1
                P={s:value}
        if count==1:
            return P
    P={}
    return P

def FindCorrectSymbol(symbols): #simple euristic, choses the first symbol that has not been assigned yet
    for s in symbols:
        return {s:True}, {s:False}