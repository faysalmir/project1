######画网络图
bh=function(zb){
for(i in 1:45){
a=zb[i,1]
b=zb[i,2]
if (zb[i,3]<0){
   zb[i,1]=b
   zb[i,2]=a
   zb[i,3]=-zb[i,3]
 } else {
   zb[i,1]=a
   zb[i,2]=b
 }
}
return(zb)}



zb1=read.csv('指标.csv')
zb1[,3]=0
names(zb1)[3]='Weight'
zb2=zb1
zb3=zb1
zb4=zb1
zb5=zb1
zb6=zb1
zb7=zb1
zb8=zb1
zb9=zb1
zb10=zb1
zb11=zb1
zb12=zb1

tau1= read.csv('收益率 results//NPS 0.05.csv')
tau2= read.csv('收益率 results//NPS 0.5.csv')
tau3= read.csv('收益率 results//NPS 0.95.csv')
tau4= read.csv('波动率 results//NPS 0.05.csv')
tau5= read.csv('波动率 results//NPS 0.5.csv')
tau6= read.csv('波动率 results//NPS 0.95.csv')
tau7= read.csv('偏度 results//NPS 0.05.csv')
tau8= read.csv('偏度 results//NPS 0.5.csv')
tau9= read.csv('偏度 results//NPS 0.95.csv')
tau10= read.csv('峰度 results//NPS 0.05.csv')
tau11= read.csv('峰度 results//NPS 0.5.csv')
tau12= read.csv('峰度 results//NPS 0.95.csv')
zb1[,3]=apply(tau1,2,mean)
zb2[,3]=apply(tau2,2,mean)
zb3[,3]=apply(tau3,2,mean)
zb4[,3]=apply(tau4,2,mean)
zb5[,3]=apply(tau5,2,mean)
zb6[,3]=apply(tau6,2,mean)
zb7[,3]=apply(tau7,2,mean)
zb8[,3]=apply(tau8,2,mean)
zb9[,3]=apply(tau9,2,mean)
zb10[,3]=apply(tau7,2,mean)
zb11[,3]=apply(tau8,2,mean)
zb12[,3]=apply(tau9,2,mean)

zb1=bh(zb1)
zb2=bh(zb2)
zb3=bh(zb3)
zb4=bh(zb4)
zb5=bh(zb5)
zb6=bh(zb6)
zb7=bh(zb7)
zb8=bh(zb8)
zb9=bh(zb9)
zb10=bh(zb10)
zb11=bh(zb11)
zb12=bh(zb12)


library(igraph)
library(tidyverse)
library(ggplot2)
library(networkD3)

gdata1 = zb1
gdata2 = zb2
gdata3 = zb3
gdata4 = zb4
gdata5 = zb5
gdata6 = zb6
gdata7 = zb7
gdata8 = zb8
gdata9 = zb9
gdata10 = zb10
gdata11 = zb11
gdata12 = zb12

write.csv(zb1,'收益率0.05.csv')
write.csv(zb1,'收益率0.5.csv')
write.csv(zb1,'收益率0.95.csv')
write.csv(zb1,'波动率0.05.csv')
write.csv(zb1,'波动率0.5.csv')
write.csv(zb1,'波动率0.95.csv')
write.csv(zb1,'偏度0.05.csv')
write.csv(zb1,'偏度0.5.csv')
write.csv(zb1,'偏度0.95.csv')
write.csv(zb1,'峰度0.05.csv')
write.csv(zb1,'峰度0.5.csv')
write.csv(zb1,'峰度0.95.csv')



net1<-gnet1<-graph_from_data_frame(d=gdata1,directed = T)
E(net1)$width<-E(net1)$Weight*5#给边赋权
deg1<-degree(net1,mode = "all")#给节点赋权
V(net1)$size<-deg1*3#调整点的大小

net2<-gnet2<-graph_from_data_frame(d=gdata2,directed = T)
E(net2)$width<-E(net2)$Weight*5#给边赋权
deg2<-degree(net2,mode = "all")#给节点赋权
V(net2)$size<-deg2*3#调整点的大小


net3<-gnet3<-graph_from_data_frame(d=gdata3,directed = T)
E(net3)$width<-E(net3)$Weight*5#给边赋权
deg3<-degree(net3,mode = "all")#给节点赋权
V(net3)$size<-deg3*3#调整点的大小


net4<-gnet4<-graph_from_data_frame(d=gdata4,directed = T)
E(net4)$width<-E(net4)$Weight*5#给边赋权
deg4<-degree(net4,mode = "all")#给节点赋权
V(net4)$size<-deg4*3#调整点的大小

net5<-gnet5<-graph_from_data_frame(d=gdata5,directed = T)
E(net5)$width<-E(net5)$Weight*5#给边赋权
deg5<-degree(net5,mode = "all")#给节点赋权
V(net5)$size<-deg5*3#调整点的大小

net6<-gnet6<-graph_from_data_frame(d=gdata6,directed = T)
E(net6)$width<-E(net6)$Weight*5#给边赋权
deg6<-degree(net6,mode = "all")#给节点赋权
V(net6)$size<-deg6*3#调整点的大小

net7<-gnet7<-graph_from_data_frame(d=gdata7,directed = T)
E(net7)$width<-E(net7)$Weight*5#给边赋权
deg7<-degree(net7,mode = "all")#给节点赋权
V(net7)$size<-deg7*3#调整点的大小

net8<-gnet8<-graph_from_data_frame(d=gdata8,directed = T)
E(net8)$width<-E(net8)$Weight*5#给边赋权
deg8<-degree(net8,mode = "all")#给节点赋权
V(net8)$size<-deg8*3#调整点的大小

net9<-gnet9<-graph_from_data_frame(d=gdata9,directed = T)
E(net9)$width<-E(net9)$Weight*5#给边赋权
deg9<-degree(net9,mode = "all")#给节点赋权
V(net9)$size<-deg9*3#调整点的大小

net10<-gnet10<-graph_from_data_frame(d=gdata7,directed = T)
E(net10)$width<-E(net10)$Weight*5#给边赋权
deg10<-degree(net10,mode = "all")#给节点赋权
V(net10)$size<-deg10*3#调整点的大小

net11<-gnet11<-graph_from_data_frame(d=gdata11,directed = T)
E(net11)$width<-E(net11)$Weight*5#给边赋权
deg11<-degree(net11,mode = "all")#给节点赋权
V(net11)$size<-deg11*3#调整点的大小

net12<-gnet12<-graph_from_data_frame(d=gdata9,directed = T)
E(net12)$width<-E(net12)$Weight*5#给边赋权
deg12<-degree(net12,mode = "all")#给节点赋权
V(net12)$size<-deg12*3#调整点的大小

par(mfrow = c(4, 3),mar=c(0.5,0.5,1,0.5))
plot(net1,edge.color="gray58",vertex.color="skyblue1",layout=layout.svd,main='Return (tau=0.05)')#确定节点和连边颜色
plot(net2,edge.color="gray58",vertex.color="skyblue1",layout=layout.svd,main='Return (tau=0.5)')#确定节点和连边颜色
plot(net3,edge.color="gray58",vertex.color="skyblue1",layout=layout.svd,main='Return (tau=0.95)')#确定节点和连边颜色

plot(net4,edge.color="gray58",vertex.color="skyblue1",layout=layout.svd,main='Volatility (tau=0.05)')#确定节点和连边颜色
plot(net5,edge.color="gray58",vertex.color="skyblue1",layout=layout.svd,main='Volatility (tau=0.5)')#确定节点和连边颜色
plot(net6,edge.color="gray58",vertex.color="skyblue1",layout=layout.svd,main='Volatility (tau=0.95)')#确定节点和连边颜色

plot(net7,edge.color="gray58",vertex.color="skyblue1",layout=layout.svd,main='Skewness (tau=0.05)')#确定节点和连边颜色
plot(net8,edge.color="gray58",vertex.color="skyblue1",layout=layout.svd,main='Skewness (tau=0.5)')#确定节点和连边颜色
plot(net9,edge.color="gray58",vertex.color="skyblue1",layout=layout.svd,main='Skewness (tau=0.95)')#确定节点和连边颜色

plot(net10,edge.color="gray58",vertex.color="skyblue1",layout=layout.svd,main='Kurtosis (tau=0.05)')#确定节点和连边颜色
plot(net11,edge.color="gray58",vertex.color="skyblue1",layout=layout.svd,main='Kurtosis (tau=0.5)')#确定节点和连边颜色
plot(net12,edge.color="gray58",vertex.color="skyblue1",layout=layout.svd,main='Kurtosis (tau=0.95)')#确定节点和连边颜色





####计算网络统计结果
gnet=gnet1
apl<-mean_distance(gnet)##计算平均路径长度
trans<-transitivity(gnet)#计算全局聚类系数
density<-graph.density(gnet)#计算网络密度
closeness<-names(which.max(closeness(gnet,mode="in")))##计算接近中心度，点与其他点距离之和的倒数
betweenness<-names(which.max(betweenness(gnet,normalized=T)))#查看点的中间中心度,
evcent<-names(which.max(evcent(gnet,scale = F)$vector))#计算点的特征向量中心度
pagerank<-names(which.max(page.rank(gnet)$vector))#计算邻接矩阵,计算点的pagerank中心度
c1=c(apl,trans,density,closeness,betweenness,evcent,pagerank) 

gnet=gnet2
apl<-mean_distance(gnet)##计算平均路径长度
trans<-transitivity(gnet)#计算全局聚类系数
density<-graph.density(gnet)#计算网络密度
closeness<-names(which.max(closeness(gnet,mode="in")))##计算接近中心度，点与其他点距离之和的倒数
betweenness<-names(which.max(betweenness(gnet,normalized=T)))#查看点的中间中心度,
evcent<-names(which.max(evcent(gnet,scale = F)$vector))#计算点的特征向量中心度
pagerank<-names(which.max(page.rank(gnet)$vector))#计算邻接矩阵,计算点的pagerank中心度
c2=c(apl,trans,density,closeness,betweenness,evcent,pagerank) 

gnet=gnet3
apl<-mean_distance(gnet)##计算平均路径长度
trans<-transitivity(gnet)#计算全局聚类系数
density<-graph.density(gnet)#计算网络密度
closeness<-names(which.max(closeness(gnet,mode="in")))##计算接近中心度，点与其他点距离之和的倒数
betweenness<-names(which.max(betweenness(gnet,normalized=T)))#查看点的中间中心度,
evcent<-names(which.max(evcent(gnet,scale = F)$vector))#计算点的特征向量中心度
pagerank<-names(which.max(page.rank(gnet)$vector))#计算邻接矩阵,计算点的pagerank中心度
c3=c(apl,trans,density,closeness,betweenness,evcent,pagerank) 

gnet=gnet4
apl<-mean_distance(gnet)##计算平均路径长度
trans<-transitivity(gnet)#计算全局聚类系数
density<-graph.density(gnet)#计算网络密度
closeness<-names(which.max(closeness(gnet,mode="in")))##计算接近中心度，点与其他点距离之和的倒数
betweenness<-names(which.max(betweenness(gnet,normalized=T)))#查看点的中间中心度,
evcent<-names(which.max(evcent(gnet,scale = F)$vector))#计算点的特征向量中心度
pagerank<-names(which.max(page.rank(gnet)$vector))#计算邻接矩阵,计算点的pagerank中心度
c4=c(apl,trans,density,closeness,betweenness,evcent,pagerank) 

gnet=gnet5
apl<-mean_distance(gnet)##计算平均路径长度
trans<-transitivity(gnet)#计算全局聚类系数
density<-graph.density(gnet)#计算网络密度
closeness<-names(which.max(closeness(gnet,mode="in")))##计算接近中心度，点与其他点距离之和的倒数
betweenness<-names(which.max(betweenness(gnet,normalized=T)))#查看点的中间中心度,
evcent<-names(which.max(evcent(gnet,scale = F)$vector))#计算点的特征向量中心度
pagerank<-names(which.max(page.rank(gnet)$vector))#计算邻接矩阵,计算点的pagerank中心度
c5=c(apl,trans,density,closeness,betweenness,evcent,pagerank) 

gnet=gnet6
apl<-mean_distance(gnet)##计算平均路径长度
trans<-transitivity(gnet)#计算全局聚类系数
density<-graph.density(gnet)#计算网络密度
closeness<-names(which.max(closeness(gnet,mode="in")))##计算接近中心度，点与其他点距离之和的倒数
betweenness<-names(which.max(betweenness(gnet,normalized=T)))#查看点的中间中心度,
evcent<-names(which.max(evcent(gnet,scale = F)$vector))#计算点的特征向量中心度
pagerank<-names(which.max(page.rank(gnet)$vector))#计算邻接矩阵,计算点的pagerank中心度
c6=c(apl,trans,density,closeness,betweenness,evcent,pagerank) 


gnet=gnet7
apl<-mean_distance(gnet)##计算平均路径长度
trans<-transitivity(gnet)#计算全局聚类系数
density<-graph.density(gnet)#计算网络密度
closeness<-names(which.max(closeness(gnet,mode="in")))##计算接近中心度，点与其他点距离之和的倒数
betweenness<-names(which.max(betweenness(gnet,normalized=T)))#查看点的中间中心度,
evcent<-names(which.max(evcent(gnet,scale = F)$vector))#计算点的特征向量中心度
pagerank<-names(which.max(page.rank(gnet)$vector))#计算邻接矩阵,计算点的pagerank中心度
c7=c(apl,trans,density,closeness,betweenness,evcent,pagerank) 

gnet=gnet8
apl<-mean_distance(gnet)##计算平均路径长度
trans<-transitivity(gnet)#计算全局聚类系数
density<-graph.density(gnet)#计算网络密度
closeness<-names(which.max(closeness(gnet,mode="in")))##计算接近中心度，点与其他点距离之和的倒数
betweenness<-names(which.max(betweenness(gnet,normalized=T)))#查看点的中间中心度,
evcent<-names(which.max(evcent(gnet,scale = F)$vector))#计算点的特征向量中心度
pagerank<-names(which.max(page.rank(gnet)$vector))#计算邻接矩阵,计算点的pagerank中心度
c8=c(apl,trans,density,closeness,betweenness,evcent,pagerank) 


gnet=gnet9
apl<-mean_distance(gnet)##计算平均路径长度
trans<-transitivity(gnet)#计算全局聚类系数
density<-graph.density(gnet)#计算网络密度
closeness<-names(which.max(closeness(gnet,mode="in")))##计算接近中心度，点与其他点距离之和的倒数
betweenness<-names(which.max(betweenness(gnet,normalized=T)))#查看点的中间中心度,
evcent<-names(which.max(evcent(gnet,scale = F)$vector))#计算点的特征向量中心度
pagerank<-names(which.max(page.rank(gnet)$vector))#计算邻接矩阵,计算点的pagerank中心度
c9=c(apl,trans,density,closeness,betweenness,evcent,pagerank) 


gnet=gnet10
apl<-mean_distance(gnet)##计算平均路径长度
trans<-transitivity(gnet)#计算全局聚类系数
density<-graph.density(gnet)#计算网络密度
closeness<-names(which.max(closeness(gnet,mode="in")))##计算接近中心度，点与其他点距离之和的倒数
betweenness<-names(which.max(betweenness(gnet,normalized=T)))#查看点的中间中心度,
evcent<-names(which.max(evcent(gnet,scale = F)$vector))#计算点的特征向量中心度
pagerank<-names(which.max(page.rank(gnet)$vector))#计算邻接矩阵,计算点的pagerank中心度
c10=c(apl,trans,density,closeness,betweenness,evcent,pagerank) 

gnet=gnet11
apl<-mean_distance(gnet)##计算平均路径长度
trans<-transitivity(gnet)#计算全局聚类系数
density<-graph.density(gnet)#计算网络密度
closeness<-names(which.max(closeness(gnet,mode="in")))##计算接近中心度，点与其他点距离之和的倒数
betweenness<-names(which.max(betweenness(gnet,normalized=T)))#查看点的中间中心度,
evcent<-names(which.max(evcent(gnet,scale = F)$vector))#计算点的特征向量中心度
pagerank<-names(which.max(page.rank(gnet)$vector))#计算邻接矩阵,计算点的pagerank中心度
c11=c(apl,trans,density,closeness,betweenness,evcent,pagerank) 


gnet=gnet12
apl<-mean_distance(gnet)##计算平均路径长度
trans<-transitivity(gnet)#计算全局聚类系数
density<-graph.density(gnet)#计算网络密度
closeness<-names(which.max(closeness(gnet,mode="in")))##计算接近中心度，点与其他点距离之和的倒数
betweenness<-names(which.max(betweenness(gnet,normalized=T)))#查看点的中间中心度,
evcent<-names(which.max(evcent(gnet,scale = F)$vector))#计算点的特征向量中心度
pagerank<-names(which.max(page.rank(gnet)$vector))#计算邻接矩阵,计算点的pagerank中心度
c12=c(apl,trans,density,closeness,betweenness,evcent,pagerank) 



c=rbind(c1,c2,c3,c4,c5,c6,c7,c8,c9,c10,c11,c12)

write.table(c,"网络.csv",sep = ",")






######画总溢出指数图
return= read.csv('ols_收益率//total OLS1 RW=200.csv')
volatility = read.csv('ols_波动率//total OLS1 RW=200.csv')
skewness= read.csv('ols_偏度//total OLS1 RW=200.csv')
kurtosis= read.csv('ols_峰度//total OLS1 RW=200.csv')
return= read.csv('ols_收益率//total OLS1 RW=200.csv')
volatility = read.csv('ols_波动率//total OLS1 RW=200.csv')
skewness= read.csv('ols_偏度//total OLS1 RW=200.csv')
kurtosis= read.csv('ols_峰度//total OLS1 RW=200.csv')

plot(return[,1],type="l",xaxt="n",xlab = " ",ylab='',ylim=c(20,90),lwd=2,xpd=T,cex.axis=1.5,cex.lab=1,cex.main=2.5) #xaxt="n"表示去掉原来刻度
axis(1,c(172,419,672,924,1174,1426),labels=c("2017","2018","2019","2020","2021","2022"),cex.axis=1.5)
lines(volatility[,1],type="l",,lty=2,lwd=2,col="green")
lines(skewness[,1],type="l",,lty=3,lwd=2,col="red")
lines(kurtosis[,1],type='l',lty=4,lwd=2,col="blue")
legend(1100,90,legend=c("return","volatility","skewness","kurtosis"),bty='n',lty=c(1,2,3,4),col=c("black","green","red","blue"),cex=1.5,lwd=2)


tau0.05= read.csv('收益率 results//total 0.05.csv')
tau0.5= read.csv('收益率 results//total 0.5.csv')
tau0.95= read.csv('收益率 results//total 0.95.csv')
plot(tau0.5[,1],type="l",xaxt="n",xlab = " ",ylab='',ylim=c(20,90),lwd=2,xpd=T,cex.axis=1.5,cex.lab=1,cex.main=2.5) #xaxt="n"表示去掉原来刻度
axis(1,c(172,419,672,924,1174,1426),labels=c("2017","2018","2019","2020","2021","2022"),cex.axis=1.5)
lines(tau0.05[,1],type="l",,lty=2,lwd=2,col="green")
lines(tau0.95[,1],type="l",,lty=3,lwd=2,col="red")
legend(1100,70,legend=c("tau=0.5","tau=0.05","tau=0.95"),bty='n',lty=c(1,2,3),col=c("black","green","red"),cex=1.5,lwd=2)

tau0.05= read.csv('波动率 results//total 0.05.csv')
tau0.5= read.csv('波动率 results//total 0.5.csv')
tau0.95= read.csv('波动率 results//total 0.95.csv')
plot(tau0.5[,1],type="l",xaxt="n",xlab = " ",ylab='',ylim=c(20,95),lwd=2,xpd=T,cex.axis=1.5,cex.lab=1,cex.main=2.5) #xaxt="n"表示去掉原来刻度
axis(1,c(172,419,672,924,1174,1426),labels=c("2017","2018","2019","2020","2021","2022"),cex.axis=1.5)
lines(tau0.05[,1],type="l",,lty=2,lwd=2,col="green")
lines(tau0.95[,1],type="l",,lty=3,lwd=2,col="red")
legend(1100,75,legend=c("tau=0.5","tau=0.05","tau=0.95"),bty='n',lty=c(1,2,3),col=c("black","green","red"),cex=1.5,lwd=2)


tau0.05= read.csv('偏度 results//total 0.05.csv')
tau0.5= read.csv('偏度 results//total 0.5.csv')
tau0.95= read.csv('偏度 results//total 0.95.csv')
plot(tau0.5[,1],type="l",xaxt="n",xlab = " ",ylab='',ylim=c(10,90),lwd=2,xpd=T,cex.axis=1.5,cex.lab=1,cex.main=2.5) #xaxt="n"表示去掉原来刻度
axis(1,c(172,419,672,924,1174,1426),labels=c("2017","2018","2019","2020","2021","2022"),cex.axis=1.5)
lines(tau0.05[,1],type="l",,lty=2,lwd=2,col="green")
lines(tau0.95[,1],type="l",,lty=3,lwd=2,col="red")
legend(1250,25,legend=c("tau=0.5","tau=0.05","tau=0.95"),bty='n',lty=c(1,2,3),col=c("black","green","red"),cex=1.5,lwd=2)

tau0.05= read.csv('峰度 results//total 0.05.csv')
tau0.5= read.csv('峰度 results//total 0.5.csv')
tau0.95= read.csv('峰度 results//total 0.95.csv')
plot(tau0.5[,1],type="l",xaxt="n",xlab = " ",ylab='',ylim=c(5,95),lwd=2,xpd=T,cex.axis=1.5,cex.lab=1,cex.main=2.5) #xaxt="n"表示去掉原来刻度
axis(1,c(172,419,672,924,1174,1426),labels=c("2017","2018","2019","2020","2021","2022"),cex.axis=1.5)
lines(tau0.05[,1],type="l",,lty=2,lwd=2,col="green")
lines(tau0.95[,1],type="l",,lty=3,lwd=2,col="red")
legend(1250,65,legend=c("tau=0.5","tau=0.05","tau=0.95"),bty='n',lty=c(1,2,3),col=c("black","green","red"),cex=1.5,lwd=2)


#########热力图 ######画净溢出指数图
tau0.05= read.csv('收益率 results//net 0.05.csv')
tau0.1= read.csv('收益率 results//net 0.1.csv')
tau0.15= read.csv('收益率 results//net 0.15.csv')
tau0.2= read.csv('收益率 results//net 0.2.csv')
tau0.25= read.csv('收益率 results//net 0.25.csv')
tau0.3= read.csv('收益率 results//net 0.3.csv')
tau0.35= read.csv('收益率 results//net 0.35.csv')
tau0.4= read.csv('收益率 results//net 0.4.csv')
tau0.45= read.csv('收益率 results//net 0.45.csv')
tau0.5= read.csv('收益率 results//net 0.5.csv')
tau0.55= read.csv('收益率 results//net 0.55.csv')
tau0.6= read.csv('收益率 results//net 0.6.csv')
tau0.65= read.csv('收益率 results//net 0.65.csv')
tau0.7= read.csv('收益率 results//net 0.7.csv')
tau0.75= read.csv('收益率 results//net 0.75.csv')
tau0.8= read.csv('收益率 results//net 0.8.csv')
tau0.85= read.csv('收益率 results//net 0.85.csv')
tau0.9= read.csv('收益率 results//net 0.9.csv')
tau0.95= read.csv('收益率 results//net 0.95.csv')

rq=read.csv('波动率 results//total 0.1.csv')
library(pheatmap)
library(RColorBrewer)
name=c('EUA','Copper','Aluminum','Lead','Zinc','Nickel',
'Tin','Oil','Coal','Gas')

labels_col=c("2017","2018","2019","2020","2021","2022")
labels_row=c('','0.9','','0.8',
'','0.7','','0.6',
'','0.5','','0.4',
'','0.3','','0.2',
'','0.1','')




for (i in 1:10){
jpeg(paste(name[i],".jpeg"),width=100*30,height=50*30,res = 500)
M=rbind(tau0.95[,i],tau0.9[,i],tau0.85[,i],tau0.8[,i],
tau0.75[,i],tau0.7[,i],tau0.65[,i],tau0.6[,i],
tau0.55[,i],tau0.5[,i],tau0.45[,i],tau0.4[,i],
tau0.35[,i],tau0.3[,i],tau0.25[,i],tau0.2[,i],
tau0.15[,i],tau0.1[,i],tau0.05[,i])
a=floor(range(M)[1])
b=ceiling(range(M)[2])
bk=c(seq(a,-0.001,by=0.001),seq(0,b,by=0.001))
color1 = c(colorRampPalette(colors = c("blue","white"))(length(seq(a,-0.001,by=0.001))),
colorRampPalette(colors = c("white","red"))(length(seq(0,b,by=0.001))))
pheatmap(M, 
cluster_rows = FALSE, cluster_cols = FALSE,color=color1,
labels_col=labels_col,labels_row=labels_row,angle_col = "315",
fontsize_row = 10, fontsize_col=10, fondsize = 10,main=name[i],
legend_breaks=seq(-20,20,2),breaks=bk)
dev.off()
}


tau0.05= read.csv('波动率 results//net 0.05.csv')
tau0.1= read.csv('波动率 results//net 0.1.csv')
tau0.15= read.csv('波动率 results//net 0.15.csv')
tau0.2= read.csv('波动率 results//net 0.2.csv')
tau0.25= read.csv('波动率 results//net 0.25.csv')
tau0.3= read.csv('波动率 results//net 0.3.csv')
tau0.35= read.csv('波动率 results//net 0.35.csv')
tau0.4= read.csv('波动率 results//net 0.4.csv')
tau0.45= read.csv('波动率 results//net 0.45.csv')
tau0.5= read.csv('波动率 results//net 0.5.csv')
tau0.55= read.csv('波动率 results//net 0.55.csv')
tau0.6= read.csv('波动率 results//net 0.6.csv')
tau0.65= read.csv('波动率 results//net 0.65.csv')
tau0.7= read.csv('波动率 results//net 0.7.csv')
tau0.75= read.csv('波动率 results//net 0.75.csv')
tau0.8= read.csv('波动率 results//net 0.8.csv')
tau0.85= read.csv('波动率 results//net 0.85.csv')
tau0.9= read.csv('波动率 results//net 0.9.csv')
tau0.95= read.csv('波动率 results//net 0.95.csv')

rq=read.csv('波动率 results//total 0.1.csv')
install.packages('pheatmap')
library(pheatmap)
library(RColorBrewer)
name=c('EUA','Copper','Aluminum','Lead','Zinc','Nickel',
'Tin','Oil','Coal','Gas')

labels_col=c("2017","2018","2019","2020","2021","2022")
labels_row=c('','0.9','','0.8',
'','0.7','','0.6',
'','0.5','','0.4',
'','0.3','','0.2',
'','0.1','')


for (i in 1:10){
jpeg(paste(name[i],".jpeg"),width=100*30,height=50*30,res = 500)
M=rbind(tau0.95[,i],tau0.9[,i],tau0.85[,i],tau0.8[,i],
tau0.75[,i],tau0.7[,i],tau0.65[,i],tau0.6[,i],
tau0.55[,i],tau0.5[,i],tau0.45[,i],tau0.4[,i],
tau0.35[,i],tau0.3[,i],tau0.25[,i],tau0.2[,i],
tau0.15[,i],tau0.1[,i],tau0.05[,i])
a=floor(range(M)[1])
b=ceiling(range(M)[2])
bk=c(seq(a,-0.001,by=0.001),seq(0,b,by=0.001))
color1 = c(colorRampPalette(colors = c("blue","white"))(length(seq(a,-0.001,by=0.001))),
colorRampPalette(colors = c("white","red"))((length(seq(0,b,by=0.001)))))
pheatmap(M, 
cluster_rows = FALSE, cluster_cols = FALSE,color=color1,
labels_col=labels_col,labels_row=labels_row,angle_col = "315",
fontsize_row = 10, fontsize_col=10, fondsize = 10,main=name[i],
legend_breaks=seq(-100,100,10),breaks=bk)
dev.off()
}


tau0.05= read.csv('偏度 results//net 0.05.csv')
tau0.1= read.csv('偏度 results//net 0.1.csv')
tau0.15= read.csv('偏度 results//net 0.15.csv')
tau0.2= read.csv('偏度 results//net 0.2.csv')
tau0.25= read.csv('偏度 results//net 0.25.csv')
tau0.3= read.csv('偏度 results//net 0.3.csv')
tau0.35= read.csv('偏度 results//net 0.35.csv')
tau0.4= read.csv('偏度 results//net 0.4.csv')
tau0.45= read.csv('偏度 results//net 0.45.csv')
tau0.5= read.csv('偏度 results//net 0.5.csv')
tau0.55= read.csv('偏度 results//net 0.55.csv')
tau0.6= read.csv('偏度 results//net 0.6.csv')
tau0.65= read.csv('偏度 results//net 0.65.csv')
tau0.7= read.csv('偏度 results//net 0.7.csv')
tau0.75= read.csv('偏度 results//net 0.75.csv')
tau0.8= read.csv('偏度 results//net 0.8.csv')
tau0.85= read.csv('偏度 results//net 0.85.csv')
tau0.9= read.csv('偏度 results//net 0.9.csv')
tau0.95= read.csv('偏度 results//net 0.95.csv')


library(pheatmap)
library(RColorBrewer)
name=c('EUA','Copper','Aluminum','Lead','Zinc','Nickel',
'Tin','Oil','Coal','Gas')

labels_col=c("2017","2018","2019","2020","2021","2022")
labels_row=c('','0.9','','0.8',
'','0.7','','0.6',
'','0.5','','0.4',
'','0.3','','0.2',
'','0.1','')


for (i in 1:10){
jpeg(paste(name[i],".jpeg"),width=100*30,height=50*30,res = 500)
M=rbind(tau0.95[,i],tau0.9[,i],tau0.85[,i],tau0.8[,i],
tau0.75[,i],tau0.7[,i],tau0.65[,i],tau0.6[,i],
tau0.55[,i],tau0.5[,i],tau0.45[,i],tau0.4[,i],
tau0.35[,i],tau0.3[,i],tau0.25[,i],tau0.2[,i],
tau0.15[,i],tau0.1[,i],tau0.05[,i])
a=floor(range(M)[1])
b=ceiling(range(M)[2])
bk=c(seq(a,-0.001,by=0.001),seq(0,b,by=0.001))
color1 = c(colorRampPalette(colors = c("blue","white"))(length(seq(a,-0.001,by=0.001))),
colorRampPalette(colors = c("white","red"))((length(seq(0,b,by=0.001)))))
pheatmap(M, 
cluster_rows = FALSE, cluster_cols = FALSE,color=color1,
labels_col=labels_col,labels_row=labels_row,angle_col = "315",
fontsize_row = 10, fontsize_col=10, fondsize = 10,main=name[i],
legend_breaks=seq(-100,100,10),breaks=bk)
dev.off()
}


tau0.05= read.csv('峰度 results//net 0.05.csv')
tau0.1= read.csv('峰度 results//net 0.1.csv')
tau0.15= read.csv('峰度 results//net 0.15.csv')
tau0.2= read.csv('峰度 results//net 0.2.csv')
tau0.25= read.csv('峰度 results//net 0.25.csv')
tau0.3= read.csv('峰度 results//net 0.3.csv')
tau0.35= read.csv('峰度 results//net 0.35.csv')
tau0.4= read.csv('峰度 results//net 0.4.csv')
tau0.45= read.csv('峰度 results//net 0.45.csv')
tau0.5= read.csv('峰度 results//net 0.5.csv')
tau0.55= read.csv('峰度 results//net 0.55.csv')
tau0.6= read.csv('峰度 results//net 0.6.csv')
tau0.65= read.csv('峰度 results//net 0.65.csv')
tau0.7= read.csv('峰度 results//net 0.7.csv')
tau0.75= read.csv('峰度 results//net 0.75.csv')
tau0.8= read.csv('峰度 results//net 0.8.csv')
tau0.85= read.csv('峰度 results//net 0.85.csv')
tau0.9= read.csv('峰度 results//net 0.9.csv')
tau0.95= read.csv('峰度 results//net 0.95.csv')

rq=read.csv('波动率 results//total 0.1.csv')
library(pheatmap)
library(RColorBrewer)
name=c('EUA','Copper','Aluminum','Lead','Zinc','Nickel',
'Tin','Oil','Coal','Gas')

labels_col=c("2017","2018","2019","2020","2021","2022")
labels_row=c('','0.9','','0.8',
'','0.7','','0.6',
'','0.5','','0.4',
'','0.3','','0.2',
'','0.1','')


for (i in 1:10){
jpeg(paste(name[i],".jpeg"),width=100*30,height=50*30,res = 500)
M=rbind(tau0.95[,i],tau0.9[,i],tau0.85[,i],tau0.8[,i],
tau0.75[,i],tau0.7[,i],tau0.65[,i],tau0.6[,i],
tau0.55[,i],tau0.5[,i],tau0.45[,i],tau0.4[,i],
tau0.35[,i],tau0.3[,i],tau0.25[,i],tau0.2[,i],
tau0.15[,i],tau0.1[,i],tau0.05[,i])
a=floor(range(M)[1])
b=ceiling(range(M)[2])
bk=c(seq(a,-0.001,by=0.001),seq(0,b,by=0.001))
color1 = c(colorRampPalette(colors = c("blue","white"))(length(seq(a,-0.001,by=0.001))),
colorRampPalette(colors = c("white","red"))((length(seq(0,b,by=0.001)))))
pheatmap(M, 
cluster_rows = FALSE, cluster_cols = FALSE,color=color1,
labels_col=labels_col,labels_row=labels_row,angle_col = "315",
fontsize_row = 10, fontsize_col=10, fondsize = 10,main=name[i],
legend_breaks=seq(-100,100,10),breaks=bk)
dev.off()
}







par(mfrow = c(1, 2),mar=c(0.5,0.5,5,0.5))


col1=brewer.pal(8,"Set2")
col1=brewer.pal(11,"PRGn")
col1=brewer.pal(11,"Spectral")

rownames(M)=c('0.95','0.9','0.85','0.8',
'0.75','0.7','0.65','0.6',
'0.55','0.5','0.45','0.4',
'0.35','0.3','0.25','0.2',
'0.15','0.1','0.05')
colnames(M)[3:1467]=rq[,3]










