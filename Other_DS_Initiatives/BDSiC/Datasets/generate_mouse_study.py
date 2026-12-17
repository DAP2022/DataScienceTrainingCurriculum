"""Instructor-only: regenerate the synthetic mouse-study CSVs.
This deliberately embeds QC issues and a pooled association reversal.
Running this overwrites the companion synthetic CSV files.
"""
from pathlib import Path
import numpy as np
import pandas as pd
out = Path(__file__).resolve().parent

rng=np.random.default_rng(2027)
rows=[]
for strain in ['Strain A','Strain B']:
 for treatment in ['Control','Drug X']:
  for batch in ['Batch 1','Batch 2']:
   for i in range(20):
    w=rng.normal(24 if strain=='Strain A' else 32,2.0)
    # The weight-expression relationship is weakly negative within strain, but between-strain means differ.
    e=(5.0 if strain=='Strain A' else 8.0)-0.12*(w-(24 if strain=='Strain A' else 32))+(0.55 if treatment=='Drug X' else 0)+rng.normal(0,.55)
    p=.30+(.18 if treatment=='Drug X' else 0)+(.12 if strain=='Strain B' else 0)
    response='Responder' if rng.random()<p else 'Non-responder'
    rows.append([f'M{len(rows)+1:03d}',strain,treatment,batch,round(w,1),round(e,2),'Passed',response])
cols=['Mouse_ID','Mouse_Strain','Treatment_Group','Batch','Body_Weight_g','Gene_Expression','Assay_status','Response_Day28']
raw=pd.DataFrame(rows,columns=cols)
# Inject only documented, auditable problems.
raw.loc[raw.Mouse_ID=='M003','Body_Weight_g']=-24.1
raw.loc[raw.Mouse_ID=='M151','Body_Weight_g']=44.5
for batch,n in [('Batch 1',2),('Batch 2',7)]:
 ids=rng.choice(raw.index[raw.Batch==batch],n,replace=False)
 raw.loc[ids,'Gene_Expression']=np.nan; raw.loc[ids,'Assay_status']='Failed'
raw=pd.concat([raw,raw.loc[raw.Mouse_ID=='M012']],ignore_index=True).sample(frac=1,random_state=2027).reset_index(drop=True)
clean=raw.drop_duplicates().copy(); clean.loc[clean.Body_Weight_g<0,'Body_Weight_g']=np.nan
clean=clean.sort_values('Mouse_ID').reset_index(drop=True)
raw.to_csv(out/'mouse_study_raw.csv',index=False); clean.to_csv(out/'mouse_study_clean.csv',index=False)
