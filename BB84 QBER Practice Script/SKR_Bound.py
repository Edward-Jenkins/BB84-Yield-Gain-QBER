#GLLP SKR Bound for BB84 Protocol
from MathsFunc import binary_entropy

class GLLP:

    def __init__(self,errorCorrectionInefficiency):
        self.f_ec=errorCorrectionInefficiency


    def Get_SKR_Bound(self,observables,siftingFactor,singlePhotonObs): 
        
        Q1=singlePhotonObs['Q1']
        Q_mu=observables['Q_mu']
        e1_Z=singlePhotonObs['e1_Z']
        e1_X=singlePhotonObs['e1_X']
        E_mu=observables['QBER']["Z"]

        #Calculate asymptotic GLLP upper bound for BB84 protocol
        SKR=siftingFactor*(Q1*(1-binary_entropy(e1_X))-Q_mu*siftingFactor*binary_entropy(E_mu))

        #Enforce minimum SKR of 0
        if SKR<0:
            SKR=0

        return SKR
        
