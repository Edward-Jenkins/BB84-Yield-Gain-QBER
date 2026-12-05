#Simple BB84 Learining Script for Yield, Gain, QBER and SKR

import numpy as np
from channel import FibreChannel
from detector import Detector
from Observables import BB84
from SKR_Bound import GLLP
from Source import WCPPhotonSource

from matplotlib import pyplot as plt
#Constants

eta_det=0.5    #Detector efficiency
T_bob=0.7   #Bobs internal transmittance
alpha=0.2   #Fibre loss coefficient
p_dark=1e-6
e_det={"Z":0.02,"X":0.03}
fec=1.22

#Parameters

l=10    #Distance(s) between Alice and Bob
MeanPhotonNums=np.linspace(0.005,5,200)  #Mean photon num(s) of Alices WCP

#####################################################################################################
source=WCPPhotonSource()
channel=FibreChannel(alpha)
detector=Detector(eta_det,T_bob,p_dark,e_det)
protocol=BB84(channel,detector,source)
SKR_Bound=GLLP(fec)

Gain=[]
ErrorGain_Z=[]
ErrorGain_X=[]
QBER_Z=[]
QBER_X=[]
SKR=[]
q=protocol.siftingFactor

for mu in MeanPhotonNums:
    obs=protocol.GetObservables(mu,l)
    single_photon_obs=protocol.Single_Photon_Observables(l,mu)
    Gain.append(obs["Q_mu"])
    KeyRate=SKR_Bound.Get_SKR_Bound(obs,q,single_photon_obs)
    ErrorGain_Z.append(obs["ErrorGain"]["Z"])
    ErrorGain_X.append(obs["ErrorGain"]["X"])
    QBER_Z.append(obs["QBER"]["Z"])
    QBER_X.append(obs["QBER"]["X"])
    SKR.append(KeyRate)



# #Find minimum value of QBER
# MinQBER_X=min(QBER_X)
# for i in range(len(QBER_Z)):
#     if QBER_X[i]==MinQBER_X:
#         Optimal_Mu=MeanPhotonNums[i]
#         print(i)
#         break



#######################################################################################################

# fig,ax = plt.subplots()
# ax.set_title("Total BB84 gain vs WCP Strength")
# ax.plot(MeanPhotonNums,Gain,color="orange")
# ax.set_xlabel("Mean Photon Number per pulse")
# ax.set_ylabel("Gain per pulse")
# # plt.show()
# fig.savefig('Figures/Simple_Gain_vs_Mu')
# plt.close(fig)

# fig,ax = plt.subplots()
# ax.set_title("Error Gain vs WCP Strength")
# ax.plot(MeanPhotonNums,ErrorGain_Z,color="orange",label="Z Basis")
# ax.plot(MeanPhotonNums,ErrorGain_X,color="black",label="X Basis")
# ax.set_xlabel("Mean Photon Number per pulse")
# ax.set_ylabel("Error Gain per pulse")
# ax.legend()
# # plt.show()
# fig.savefig('Figures/Simple_ErrorGain_vs_Mu')
# plt.close(fig)

# fig,ax = plt.subplots()
# ax.set_title("QBER vs WCP Strength")
# ax.plot(MeanPhotonNums,QBER_Z,color="orange",label="Z Basis")
# ax.plot(MeanPhotonNums,QBER_X,color="black",label="X Basis")
# # ax.vlines(Optimal_Mu,0.030,0.0308,linestyles='dotted',color='red',label='Minimum QBER')
# ax.set_xlabel("Mean Photon Number per pulse")
# ax.set_ylabel("QBER")
# ax.legend()
# # plt.show()
# fig.savefig('Figures/Min_QBER_vs_Mu')
# plt.close(fig)

fig,ax=plt.subplots()
ax.set_title('GLLP SKR Bound vs Mean Photon Number')
ax.plot(MeanPhotonNums,SKR,color='purple')
ax.set_xlabel("Mean Photon Number")
ax.set_ylabel("SKR /per pulse")
plt.show()
######################################################################################################

distances = np.linspace(0,100,200)  #Distance(s) between Alice and Bob
mu=0.2

Gain=[]
ErrorGain_Z=[]
ErrorGain_X=[]
QBER_Z=[]
QBER_X=[]
SKR=[]

for d in distances:
     obs=protocol.GetObservables(mu,d)
     single_photon_obs=protocol.Single_Photon_Observables(d,mu)
     Gain.append(obs["Q_mu"])
     KeyRate=SKR_Bound.Get_SKR_Bound(obs,q,single_photon_obs)
     ErrorGain_Z.append(obs["ErrorGain"]["Z"])
     ErrorGain_X.append(obs["ErrorGain"]["X"])
     QBER_Z.append(obs["QBER"]["Z"])
     QBER_X.append(obs["QBER"]["X"])
     SKR.append(KeyRate)
#######################################################################################################################################

fig,ax=plt.subplots()
ax.set_title('GLLP SKR Bound vs Distance')
ax.plot(distances,SKR,color='purple')
ax.set_xlabel("Distance /km")
ax.set_ylabel("SKR /per pulse")
ax.set_yscale('log')
plt.show()

# fig,ax = plt.subplots()
# ax.set_title("Gain vs Distance")
# ax.plot(distances,Gain,color="orange")
# ax.set_xlabel("Distance /km")
# ax.set_ylabel("Gain")
# ax.set_yscale('log')
# plt.show()
# #fig.savefig('Figures\Simple_Gain_vs_Distance')
# plt.close(fig)


# fig,ax = plt.subplots()
# ax.set_title("QBER vs Distance")
# ax.plot(distances,QBER_Z,color="orange",label="Z Basis")
# ax.plot(distances,QBER_X,color="black",label="X Basis")
# ax.set_xlabel("Distance /km")
# ax.set_ylabel("QBER")
# ax.legend()
# plt.show()
# #fig.savefig('BB84 QBER Practice Script\Figures\Simple_QBER_vs_Distance')
# plt.close(fig)
