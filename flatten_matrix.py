import pandas as pd
import numpy as np
data=pd.read_csv("E:/AI-ML--DIPLOMA/Datasets_dip/Flatten.csv",header=None) 
print("Dataset\n",data)
a=np.array([data]) 
flat_A = a.flatten() 
print("\n",flat_A)
flat_A = a.flatten(order='F') 
print("\n",flat_A)
unique, frequency = np.unique(a, return_counts = True) 
print("\n UNIQUE VALUES :", unique)
print("\n FREQUENCY VALUE :",frequency)
