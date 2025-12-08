import matplotlib.pyplot as plt # instalimi dhe importimi i libraris

# x = [1,2,3,4,5]
# y = [3,1,9,4,6] #lexon te dhena ne formatin list

# plt.plot(x, y, color="red", marker="*", ls="dotted", lw=2.5) #e nderton vijen e grafit
# plt.title("Grafik me List", loc="center")#titulli i grafit
# plt.xlabel("X")# boshti kordinativ X
# plt.ylabel("Y")# boshti kordinativ Y
# plt.grid(c="green", ls = "dashed")
# plt.savefig("notat.png")#me e ruajt grafin si fotografi
# plt.show()#shfaqja e grafit 

#---------------------------------------------------------------------------------

# matplotlib me Tuple

# x = (1,2,3,4,5)
# y = (8,12,5,19,1)

# plt.plot(x, y, color='orange')
# plt.title("Grafik me tuple")
# plt.xlabel("Boshti X")
# plt.ylabel("Boshti Y")
# plt.grid(c="blue", ls = "dotted", lw = 0.5)
# plt.show()

#-------------------------------------------------------------------------------
#detyre

# ora = (6,8,10,12,14,16,18)
# temperatura = (4,18,15,10,13,20,10)
# plt.plot(ora, temperatura, color='orange')
# plt.title("Temperatura ditore")
# plt.xlabel("Ora")
# plt.ylabel("Temperatura")
# plt.grid(c="blue", ls = "dotted" , lw=0.5)
# plt.show()

#---------------------------------------------------------------------------------

# x = [2,4,6,8,10]
# y = [10,20,30,40,50]
# z = [5,10,15,20,25]

# plt.plot(x,y, c="red", marker="*")
# plt.plot(x,z, c="green", marker = "^")
# plt.xlabel("Boshti kordinativ X")
# plt.ylabel("Boshti kordinativ Y")
# plt.title("Te dhenat e kompanise")
# plt.grid()
# plt.show()

#---------------------------------------------------------------------------------

# yy = [30,60,90,10,20]
# plt.plot(yy)
# font1 = {'family':'serif','color':'red','size':20}
# plt.xlabel("Boshti X", fontdict=font1)
# plt.ylabel("Boshti Y",fontdict=font1)
# font2 = {'family':'cursive','color':'green', 'size':25}
# plt.title("Shfaqja e te dhenave",fontdict=font2)
# plt.savefig("plot.png")
# plt.grid()
# plt.show()


#matplotlib me Bars

# emrat = ["Ana","Blerta","Driton","Luan"]
# notat = [85,90,78,92]

# ngjyra = ["blue", "red", "green", "yellow"]
# plt.bar(emrat, notat, color=ngjyra)# grafi me bars
# plt.ylim(0, 100)#percaktimi i limitit te boshtit Y
# plt.title("Notat e studenteve")
# plt.xlabel("Emrat")
# plt.ylabel("Nota")
# plt.savefig("bars.png")
# plt.show()

### -----------------------------------------------------------------------------

gjuhet = ["Python","Php","Javascript","C++"]
njohurite = [80,88,95,76]

plt.barh(gjuhet, njohurite, color="lightblue")
plt.ylabel("Gjuhet programuese")
plt.xlabel("Niveli i njohuve")
plt.title("Njohuria e gjuheve programuese")
plt.grid()
plt.show()