import numpy as np
class WCPPhotonSource:
        
    def GetEmissionProbs(self,mu):
        P0=np.exp(-mu)
        P1=np.exp(-mu)*(mu)
        PM=1-P1-P0

        return {"P0":P0,
                "P1":P1,
                "PM":PM}
