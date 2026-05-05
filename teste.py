list_mds=[]
cont=0
mds_maiores=0
media_turma=0
media=float(input("digite a media da turma :"))
while cont<5:
    media_aluno=float(input("digite a media obtida pelo aluno:"))
    media_turma=media_turma+media_aluno
    if media_aluno>media:
        mds_maiores+=1
    else:
        mds_maiores*1
    cont+=1


media_turma=media_turma/5
print("media da turma:",media_turma)
print("quantidade de alunos acima da media:",mds_maiores)        


