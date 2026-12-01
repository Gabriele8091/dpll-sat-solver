from AIProject_Dimacsvariant import *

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

def FindCorrectSymbol(symbolCount, symbolValue,symbols):
    #SymbolCount contains a list of tuple with the symbol and a value that is the number of times we find the symbol in the formule, it's ordered from the most common to the rarest. SymbolValue contains tuples with the symbol and a value as it follows: #positive -#negative order by the least
    indexmin=0
    indexmax=-1
    indexCount=0
    while True:
        if (symbolValue[indexmin][0]!=0 or symbolValue[indexmax][0]!=0) and indexmin< len(symbolValue)+indexmax+1:
            Max=abs(symbolValue[indexmin][0])
            index=indexmin
            if Max<abs(symbolValue[indexmax][0]):
                Max=symbolValue[indexmax][0]
                index=indexmax
                indexmax-=1
            else:
                indexmin+=1
            P=symbolValue[index]
            key = P[1]
            if key in symbols:
                return {P[1]: (True if P[0] > 0 else False)}
        elif indexCount < len(symbolCount):
            P=symbolCount[indexCount]
            key = P[1]
            if key in symbols:
                  return {P[1]:True}
            else:
                indexCount+=1
    return None