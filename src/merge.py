import pandas as pd
fake=pd.read_csv('data/Fake.csv')
true=pd.read_csv('data/True.csv')

fake['label']=0
true['label']=1

data=pd.concat([fake,true],axis=0)

data=pd.concat([fake,true],axis=0)


data=data.sample(frac=1)
data.to_csv("data/csv",index=False)

print("data merged successfully")
print(data.shape)

