def recurringdeposit(P,M,T):
    M = P*(1+(0.8/M))**(M*T)
    print("Maturity RD amount=",M)

def savingdeposit(P,R,T):
    M = P+(P*R*T)
    print("Maturity SD amount=",M)

def fixeddeposit(P,R,T):
    M = P+(P*R*T/100)
    print("Maturity FD amount=",M)