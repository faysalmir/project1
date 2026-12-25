# install.packages("rmgarch")
library(rmgarch)
library(rugarch)

###变量1的波动率方程设定
uspec1 =ugarchspec(variance.model=list(model="sGARCH",
                                       garchOrder = c(1,1)), mean.model = list(armaOrder= c(1, 1),
                                                                               include.mean = TRUE))
### 变量2的波动率方程设定
uspec2 =ugarchspec(variance.model=list(model="sGARCH",
                                       garchOrder = c(1,1)),mean.model = list(armaOrder= c(1, 1), 
                                                                              include.mean = TRUE))

##我们需要将这两个设定（因为是两个变量）放在一个变量里，
#使用rugarch包中的multispec函数。通过这个函数，
#我们可以在后面的DCC模型估计时，对各个变量进行相应设定的估计，
#可以把它当作一个连接函数。

mspec2 = multispec(c(uspec1,uspec2))
dcc_spec = dccspec(mspec2,dccOrder= c(1,1),model="DCC",
                   distribution = c("mvnorm"))

syl= read.csv(('D:\\multilayer\\thesis\\QVAR_CDS\\data and code\\original_data\\return.csv'))

jz=matrix(,nrow=30,ncol=9)
beta=syl

for(i in 3:11){
  data=syl[,c(i,2)]
  fdcc = dccfit(dcc_spec,data)
  h12=rcov(fdcc)[1,2,]###协方差
  h1=rcov(fdcc)[1,1,]####第一列的方差
  h2=rcov(fdcc)[2,2,]###第二列的方差
  
  wt1=(h2-h12)/(h1-2*h12+h2)##第一列权重,第一列为用作对冲的资产
  wt1[wt1<0]=0
  wt1[wt1>1]=1
  beta1=h12/h1
  HE1=100*(1-var(wt1*data[,1]+(1-wt1)*data[,2])/var(data[,2]))
  HE2=100*(1-var(wt1[1:104]*data[1:104,1]+(1-wt1[1:104])*data[1:104,2])/var(data[1:104,2]))
  HE3=100*(1-var(wt1[523:590]*data[523:590,1]+(1-wt1[523:590])*data[523:590,2])/var(data[523:590,2]))
  
  jz[i-1,]=c(mean(wt1),mean(beta1),HE1,
             mean(wt1[1:104]),mean(beta1[1:104]),HE2,
             mean(wt1[523:590]),mean(beta1[523:590]),HE3)
  beta[,i]=beta1
}

for(i in 2:11){
  data=syl[,c(i,13)]
  fdcc = dccfit(dcc_spec,data)
  h12=rcov(fdcc)[1,2,]###协方差
  h1=rcov(fdcc)[1,1,]####第一列的方差
  h2=rcov(fdcc)[2,2,]###第二列的方差
  
  wt1=(h2-h12)/(h1-2*h12+h2)##第一列权重,第一列为用作对冲的资产
  wt1[wt1<0]=0
  wt1[wt1>1]=1
  beta1=h12/h1
  HE1=100*(1-var(wt1*data[,1]+(1-wt1)*data[,2])/var(data[,2]))
  HE2=100*(1-var(wt1[1:104]*data[1:104,1]+(1-wt1[1:104])*data[1:104,2])/var(data[1:104,2]))
  HE3=100*(1-var(wt1[523:590]*data[523:590,1]+(1-wt1[523:590])*data[523:590,2])/var(data[523:590,2]))
  
  jz[i+9,]=c(mean(wt1),mean(beta1),HE1,
             mean(wt1[1:104]),mean(beta1[1:104]),HE2,
             mean(wt1[523:590]),mean(beta1[523:590]),HE3)
  beta[,i+10]=beta1
}

for(i in 2:11){
  data=syl[,c(i,14)]
  fdcc = dccfit(dcc_spec,data)
  h12=rcov(fdcc)[1,2,]###协方差
  h1=rcov(fdcc)[1,1,]####第一列的方差
  h2=rcov(fdcc)[2,2,]###第二列的方差
  
  wt1=(h2-h12)/(h1-2*h12+h2)##第一列权重,第一列为用作对冲的资产
  wt1[wt1<0]=0
  wt1[wt1>1]=1
  beta1=h12/h1
  HE1=100*(1-var(wt1*data[,1]+(1-wt1)*data[,2])/var(data[,2]))
  HE2=100*(1-var(wt1[1:104]*data[1:104,1]+(1-wt1[1:104])*data[1:104,2])/var(data[1:104,2]))
  HE3=100*(1-var(wt1[523:590]*data[523:590,1]+(1-wt1[523:590])*data[523:590,2])/var(data[523:590,2]))
  
  jz[i+19,]=c(mean(wt1),mean(beta1),HE1,
             mean(wt1[1:104]),mean(beta1[1:104]),HE2,
             mean(wt1[523:590]),mean(beta1[523:590]),HE3)
  beta[,i+20]=beta1
}

write.csv(jz,'D:\\multilayer\\thesis\\QVAR_CDS\\hedge.csv')

# names(beta)=c('日期','Oil/Copper','Oil/Aluminum','Oil/Lead','Oil/Zinc','Oil/Nickel','Oil/Tin',
#               'Coal/Copper','Coal/Aluminum','Coal/Lead','Coal/Zinc','Coal/Nickel','Coal/Tin',
#               'Gas/Copper','Gas/Aluminum','Gas/Lead','Gas/Zinc','Gas/Nickel','Gas/Tin')

jpeg("D:\\multilayer\\thesis\\QVAR_CDS\\hedge.jpeg",width=200*36,height=200*60,res = 500)
par(mfrow = c(15, 2),mar=c(2,4,4,1))
for (i in 2:31){
  plot(beta[,i],type="l",xaxt="n",xlab = " ",ylab='',lwd=2,xpd=T,cex.axis=1.5,cex.lab=1,cex.main=2,main=names(beta[i])) #xaxt="n"表示去掉原来刻度
  axis(1,c(1,52,104,156,208,260,312,364,416,468,520,572,624),labels=c("2010","2011","2012","2013","2014","2015","2016","2017","2018","2019","2020","2021","2022"),cex.axis=1.5)
}
dev.off()