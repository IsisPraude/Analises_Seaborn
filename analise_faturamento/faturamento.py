import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df_fat = pd.DataFrame({'Mês': ['Jan','Jan','Jan','Fev','Fev','Fev','Mar','Mar','Mar','Abr','Abr','Abr'],
'Produto':['Mouse','Teclado','Fone de ouvido','Mouse','Teclado','Fone de ouvido','Mouse','Teclado','Fone de ouvido','Mouse','Teclado','Fone de ouvido'],
'Quantidade': [12,10,15,8,17,13,9,11,16,10,14,12],
'Preço_Unitário': [200,150,300,200,150,300,200,150,300,200,150,300]})
df_fat['Faturamento'] = (df_fat['Quantidade'] * df_fat['Preço_Unitário'])

df_line = df_fat[['Mês','Faturamento']].groupby(['Mês'],sort=False).sum()
#print(df_line)

figura = plt.figure(figsize=(20,10))
plt.suptitle('Análise faturamento 1º quadrimestre')

plt.subplot(2,2,1)
sns.lineplot(data=df_line,x='Mês',y='Faturamento',color='red',marker='o')
plt.grid(alpha=0.4,linestyle='--')
plt.xlabel('Mês')
plt.ylabel('Faturamento (R$)')
plt.title('Faturamento por mês')

plt.subplot(2,2,2)
bar = sns.barplot(data=df_fat,x='Mês',y='Faturamento',hue='Produto',palette="flare",zorder=2)
plt.grid(alpha=0.4,linestyle='--',axis='y',zorder=0)
plt.yticks(range(0,5001,500))
plt.ylabel('Faturamento (R$)')
plt.title('Faturamento mensal por produto')
sns.move_legend(bar, "upper left", bbox_to_anchor=(1, 1))

plt.subplot(2,2,3)
scatter = sns.scatterplot(data=df_fat,x='Mês',y='Faturamento',style='Produto',markers=['o','^','s'],color='red')
plt.grid(alpha=0.4,linestyle='--')
plt.yticks(range(1500,5001,500))
plt.ylabel('Faturamento (R$)')
plt.title('Relação faturamento/produto')
sns.move_legend(scatter, "upper left", bbox_to_anchor=(1, 1))

plt.subplots_adjust(bottom=0.15,wspace=0.2,hspace=0.4,left=0.05)
plt.savefig('faturamento.png')
plt.show()