#pip install apriori_python
from apriori_python import apriori 
import pandas as pd
import numpy as np
data=pd.read_csv("Apriori.csv",header=None) 
print("DataSet\n",data)
List=np.array(data)
freqItemSet, rules = apriori(List, minSup=0.25, minConf=0.25) 
print(freqItemSet)
print(rules)
