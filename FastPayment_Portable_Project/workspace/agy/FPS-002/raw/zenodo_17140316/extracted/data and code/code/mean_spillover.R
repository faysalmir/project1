2.## OLS 
# install.packages("BigVAR")
# install.packages("MTS")
library("vars")
library("BigVAR")

gfevd = function(model, n.ahead=10, normalize=TRUE, standardize=TRUE) {
  if (class(model) != "varest") {
    return("The model class is not varest!")
  }
  A = Phi(model, (n.ahead-1))
  epsilon = residuals(model)
  Sigma = t(epsilon)%*%epsilon / (model$obs)
  gi = array(0, dim(A))
  sigmas = sqrt(diag(Sigma))
  for (j in 1:dim(A)[3]) {
    gi[,,j] = t(A[,,j]%*%Sigma%*%solve(diag(sqrt(diag(Sigma)))))
  }
  
  if (standardize==TRUE){
    girf=array(NA, c(dim(gi)[1],dim(gi)[2], (dim(gi)[3])))
    for (i in 1:dim(gi)[3]){
      girf[,,i]=((gi[,,i])%*%solve(diag(diag(gi[,,1]))))
    }
    gi = girf
  }
  
  num = apply(gi^2,1:2,sum)
  den = c(apply(num,1,sum))
  fevd = t(num)/den
  if (normalize==TRUE) {
    fevd=(fevd/apply(fevd, 1, sum))
  } else {
    fevd=(fevd)
  }
  return = list(fevd=fevd, girf=gi)
}
DCA = function(CV){
  k = dim(CV)[1]
  SOFM = apply(CV,1:2,mean)*100 # spillover from others to one specific
  VSI = round(mean(100-diag(SOFM)),2)
  TO = colSums(SOFM-diag(diag(SOFM)))
  FROM = rowSums(SOFM-diag(diag(SOFM)))
  NET = TO-FROM
  NPSO = SOFM-t(SOFM)
  INC = rowSums(NPSO>0)
  ALL = rbind(format(round(cbind(SOFM,FROM),1),nsmall=1),c(format(round(TO,1),nsmall=1),format(round(sum(colSums(SOFM-diag(diag(SOFM)))),1),nsmall=1)),c(format(round(NET,1),nsmall=1),"TCI"),format(round(c(INC,VSI),1),nsmall=1))
  colnames(ALL) = c(rownames(CV),"FROM")
  rownames(ALL) = c(rownames(CV),"Contribution TO others","NET directional connectedness","NPDC transmitter")
  return = list(CT=SOFM,TCI=VSI,TO=TO,FROM=FROM,NET=NET,NPSO=NPSO,NPDC=INC,ALL=ALL)
}

DATA = read.csv('D:\\multilayer\\thesis\\QVAR_CDS\\data and code\\original_data\\return.csv')
DATE = as.Date(as.character(DATA[,1]))
Y = DATA[,-1]
k = ncol(Y)

### STATIC CONNECTEDNESS APPROACH
# nlag = 4 # VAR(4)
# nfore = 10 # 10-step ahead forecast
# var_full = VAR(Y, p=nlag, type='const')
# CV_full = gfevd(var_full, n.ahead=nfore)$fevd
# rownames(CV_full)=colnames(CV_full)=colnames(Y)
# print(DCA(CV_full))
# write.csv(DCA(CV_full)$TO, "D:\\multilayer\\thesis\\QVAR_CDS\\TO.csv")
# write.csv(DCA(CV_full)$FROM, "D:\\multilayer\\thesis\\QVAR_CDS\\FROM.csv")
# write.csv(DCA(CV_full)$NET, "D:\\multilayer\\thesis\\QVAR_CDS\\NET.csv")
### DYNAMIC CONNECTEDNESS APPROACH
t = nrow(Y)
space =104 + nlag # 200 days rolling window estimation
CV = array(NA, c(k, k, (t-space)))
colnames(CV) = rownames(CV) = colnames(Y)
for (i in 1:(t-space)) {
  var = VAR(Y[i:(space+i-1),], p=nlag)
  CV[,,i] = gfevd(var, n.ahead=nfore)$fevd
  if (i%%1000==0) {print(i)}
}

to = matrix(NA, ncol=k, nrow=(t-space))
from = matrix(NA, ncol=k, nrow=(t-space))
net = matrix(NA, ncol=k, nrow=(t-space))
ct = npso = array(NA, c(k, k, (t-space)))
total = matrix(NA, ncol=1, nrow=(t-space))
colnames(npso)=rownames(npso)=colnames(ct)=rownames(ct)=colnames(Y)
for (i in 1:(t-space)){
  vd = DCA(CV[,,i])
  ct[,,i] = vd$CT
  to[i,] = vd$TO/k
  from[i,] = vd$FROM/k
  net[i,] = vd$NET/k
  npso[,,i] = vd$NPSO/k
  total[i,] = vd$TCI
}

nps = array(NA,c(t-space,k/2*(k-1)))
colnames(nps) = 1:ncol(nps)
jk = 1
for (i in 1:k) {
  for (j in 1:k) {
    if (j<=i) {
      next
    } else {
      nps[,jk] = npso[i,j,]
      colnames(nps)[jk] = paste0(colnames(Y)[j],"-",colnames(Y)[i])
      jk = jk + 1
    } 
  }
}
write.csv(total, "D:\\multilayer\\thesis\\QVAR_CDS\\total.csv")
### AVERAGE DYNAMIC CONNECTEDNESS TABLE
print(DCA(ct/100)$ALL)
write.csv(DCA(ct/100)$ALL, "D:\\multilayer\\thesis\\QVAR_CDS\\ALL.csv")
ADCT<-DCA(ct/100)$ALL