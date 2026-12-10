#Non Teleportation BB84

import numpy as np
from channel import FibreChannel
from detector import Detector
from Observables import BB84
from SKR_Bound import Decoy_GLLP, GLLP
from Source import WCPPhotonSource

from matplotlib import pyplot as plt
#Constants

eta_det=0.045    #Detector efficiency
T_bob=1   #Bobs internal transmittance
alpha=0.21   #Fibre loss coefficient
p_dark=1.7e-6
e_det={"Z":0.03,"X":0.03}
fec=1.22

#Parameters

MeanPhotonNums=np.linspace(0.005,5,200)  #Mean photon num(s) of Alices WCP
distances=np.linspace(0,300,300)         #Distance(s) between Alice and Bob
#####################################################################################################
#Find maximum range of decoy GLLP bound for optimised mu
source=WCPPhotonSource()
channel=FibreChannel(alpha)
detector=Detector(eta_det,T_bob,p_dark,e_det)
protocol=BB84(channel,detector,source)

SKR=[]
q=protocol.siftingFactor
MaxDistanceDecoy={}

print("Running for decoy state GLLP")
MaxMuFound=False
for mu in MeanPhotonNums:
    if MaxMuFound==True:
        break
    rangeFound=False
    for l in distances:
        obs=protocol.GetObservables(mu,l)
        single_photon_obs=protocol.Single_Photon_Observables(l,mu)
        SKR_Bound=Decoy_GLLP(fec,q,single_photon_obs)
        KeyRate=SKR_Bound.Get_SKR_Bound(obs)
        #Check if the maximum range for positive keyrate has been reached
        if KeyRate==0:
            MaxDistanceDecoy.update({mu: l})
            break
        SKR.append(KeyRate)
    print(f'For mean photon number {mu}: {MaxDistanceDecoy[mu]}km')
    if MaxDistanceDecoy[mu]==0:
                MaxMuFound=True

#Find maximum range for standard GLLP
SKR=[]
q=protocol.siftingFactor
MaxDistanceStandard={}
print("Running for standard GLLP")
MaxMuFound=False
for mu in MeanPhotonNums:
    if MaxMuFound==True:
        break
    rangeFound=False
    for l in distances:
        obs=protocol.GetObservables(mu,l)
        SKR_Bound=GLLP(source.GetEmissionProbs(mu)["PM"])
        KeyRate=SKR_Bound.Get_SKR_Bound(obs)
        #Check if the maximum range for positive keyrate has been reached
        if KeyRate==0 and rangeFound==False:
            MaxDistanceStandard.update({mu:l})
            rangeFound=True
            break
        SKR.append(KeyRate)
        
    print(f'For mean photon number {mu}: {MaxDistanceStandard[mu]}km')
    #Check if the optimum mu has been found
    
    #Check if the max mean photon number for which a positive SKR can be acheived has been reached
    if MaxDistanceStandard[mu]==0:
                MaxMuFound=True

Decoy_Optimal_mu=max(MaxDistanceDecoy, key=MaxDistanceDecoy.get)  #Get mu which acheives greatest max distance for decoy and standard
Standard_Optimal_mu=max(MaxDistanceStandard, key=MaxDistanceStandard.get)
print(f'Decoy optimal mu:{Decoy_Optimal_mu}')
print(f'Standard optimal mu:{Standard_Optimal_mu}')

#Recalculate for optimal mu
#Standard GLLP:
GLLP_SKR=[]
mu=Standard_Optimal_mu
for l in distances:
    obs=protocol.GetObservables(mu,l)
    SKR_Bound=GLLP(source.GetEmissionProbs(mu)["PM"])
    KeyRate=SKR_Bound.Get_SKR_Bound(obs)
    GLLP_SKR.append(KeyRate)

#Decoy GLLP:
Decoy_GLLP_SKR=[]
mu=Decoy_Optimal_mu
for l in distances:
    obs=protocol.GetObservables(mu,l)
    single_photon_obs=protocol.Single_Photon_Observables(l,mu)
    SKR_Bound=Decoy_GLLP(fec,q,single_photon_obs)
    KeyRate=SKR_Bound.Get_SKR_Bound(obs)
    Decoy_GLLP_SKR.append(KeyRate)

print('Test Complete')
#######################################################################################################
#Plotting

fig,ax = plt.subplots()
ax.plot(distances,GLLP_SKR,color='orange',label='Non Decoy GLLP')
ax.plot(distances,Decoy_GLLP_SKR,color='black',label='Decoy GLLP')
ax.set_xlabel("Distance/km")
ax.set_ylabel("SKR /bits per pulse")
ax.set_yscale("log")
ax.set_xlim(0,200)
ax.legend()
plt.show()
