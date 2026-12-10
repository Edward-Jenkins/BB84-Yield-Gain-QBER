#Calculate Observables for BB84 protocol

import numpy as np

class BB84:

    def __init__(self,channel,detector,source):
        self.channel=channel
        self.detector=detector
        self.source=source
        self.siftingFactor=1

    def Single_Photon_Observables(self,L,mu):
        T=self.channel.GetTransmittance(L)
        eta=self.detector.GetEta(T)
        p_dark=self.detector.darkCount
        P1=self.source.GetEmissionProbs(mu)["P1"]
        e0=1/2
        e_det=self.detector.errorRate



        Y1=eta + p_dark   #Single photon yield
        Q1=P1*Y1    #Single Photon Gain

        e1_Z=(e_det['Z']*eta*T+(e0*p_dark))/Y1
        e1_X=(e_det['Z']*eta*T+e0*p_dark)/Y1


        return {"Q1":Q1,
                "e1_Z": e1_Z,
                "e1_X": e1_X}
        

    def GetObservables(self,mu,L):   #Calculate protocol observables
        #Calculate required parameters
        T=self.channel.GetTransmittance(L)
        p_dark=self.detector.darkCount
        e_det=self.detector.errorRate
        eta=self.detector.GetEta(T)

        
        Q_mu=1-((1-p_dark)**2)*np.exp(-mu*eta)  #Total gain for protocol per pulse

        ErrorGain={
            "Z": (Q_mu/2)+(1/2)*(1-p_dark)*(np.exp(-mu*eta*(1-e_det["Z"]))-np.exp(-mu*eta*e_det["Z"])),
            "X": (Q_mu/2)+(1/2)*(1-p_dark)*(np.exp(-mu*eta*(1-e_det["X"]))-np.exp(-mu*eta*e_det["X"]))
        }

        E_mu={
            "Z":ErrorGain["Z"]/(Q_mu),
            "X" :ErrorGain["X"]/(Q_mu)
        }

    

        return {"Q_mu" :Q_mu,
                "ErrorGain": ErrorGain,
                "QBER": E_mu}
