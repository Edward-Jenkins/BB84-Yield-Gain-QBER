#GLLP SKR Bounds for BB84 Protocol
from MathsFunc import binary_entropy

class Decoy_GLLP:


    def __init__(self,errorCorrectionInefficiency,siftingFactor,singleObs):
        self.f_ec=errorCorrectionInefficiency
        self.q=siftingFactor
        self.singlePhotonObs=singleObs


    def Get_SKR_Bound(self,observables): 
        
        Q1=self.singlePhotonObs['Q1']
        Q_mu=observables['Q_mu']
        e1_Z=self.singlePhotonObs['e1_Z']
        e1_X=self.singlePhotonObs['e1_X']
        E_mu=observables['QBER']["Z"]

        #Calculate asymptotic decoy GLLP upper bound for BB84 protocol
        SKR=self.q*(Q1*(1-binary_entropy(e1_X))-Q_mu*self.f_ec*binary_entropy(E_mu))

        #Enforce minimum SKR of 0
        if SKR<0:
            SKR=0

        return SKR
        
#Non Decoy GLLP Bound
class GLLP:
    def __init__(self,multiPhotonProb):
        self.P_multi=multiPhotonProb

    def Get_SKR_Bound(self,observables):

        
        Q_mu=observables['Q_mu']
        E_mu=observables['QBER']["Z"]

        #Calculate worst case untagged fraction
        Omega_WC=1-(self.P_multi/Q_mu)

        #Calculate asymptotic GLLP upper bound for BB84 protocol
        SKR=Q_mu*(Omega_WC*(1-binary_entropy(E_mu/Omega_WC))-binary_entropy(E_mu))

        #Enforce minimum SKR of 0
        if SKR<0:
            SKR=0

        return SKR
