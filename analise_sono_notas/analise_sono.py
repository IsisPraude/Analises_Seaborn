import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df_sono = pd.DataFrame({'Horas_Estudo':[6,2,4,3,5,1,2,4,1,3],
'Horas_Sono':[6,8,7,7,6,8,5,7,6,5],
'Notas':[8.5,8,9,7.5,8.2,6.5,5,7,6.8,7.5]})
df_sono['Horas_Estudo_jitter'] = (
    df_sono['Horas_Estudo'] +
    np.random.normal(0, 0.03, len(df_sono))
)

df_sono['Horas_Sono_jitter'] = (
    df_sono['Horas_Sono'] +
    np.random.normal(0, 0.03, len(df_sono))
)
#print(df_sono)

df_heat = df_sono.drop(columns=['Horas_Estudo_jitter','Horas_Sono_jitter'])
correlacao = df_heat.corr()


figura = plt.figure(figsize=(30,10))
figura.suptitle('Relação entre horas de estudo, horas de sono e notas')

plt.subplot(1,3,1)
sns.scatterplot(data=df_sono,x='Horas_Estudo_jitter',y='Horas_Sono_jitter',hue='Notas',palette='viridis',legend='full',s=100,alpha=0.7)
plt.xlabel('Horas de estudo')
plt.ylabel('Horas de sono')
plt.grid(alpha=0.3,linestyle='--')
plt.title('Correlação entre horas de estudo,\nsono e notas')

plt.subplot(1,3,2)
sns.boxplot(data= df_sono,x='Horas_Estudo',y='Notas',orient='v',saturation=0.5,fill=True,color='green')
plt.grid(alpha=0.3,linestyle='--')
plt.xlabel('Horas de estudo')
plt.ylabel('Notas')
plt.title('Distribuição das notas por horas de estudo')

plt.subplot(1,3,3)
sns.heatmap(data=correlacao,annot=True,cmap='coolwarm',linewidths=0.5,center=0,fmt='.2f')
plt.title('Correlação entre estudo, sono e notas')

plt.subplots_adjust(bottom=0.15)
plt.savefig('analise_sono.png')
plt.show()