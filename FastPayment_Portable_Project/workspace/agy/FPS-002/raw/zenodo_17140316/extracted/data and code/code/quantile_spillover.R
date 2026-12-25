1.## Quantile=0.05
QVAR = function(y,p,quantile=0.05) {
  y = as.matrix(y)
  p = p
  res1 = coef1 = NULL
  k = ncol(y)
  for (i in 1:k) {
    yx = embed(y,p+1)
    rq1 = rq(y[-c(1:p),i]~yx[,-c(1:k)],tau=quantile)
    coef = coef(rq1)[-1]
    coef1 = rbind(coef1,coef) 
    res = rq1$residuals
    res1 = cbind(res1,res)
  }
  Q = (t(res1)%*%res1)/nrow(res1)
  results = list(B=coef1,Q=Q)
}
tvp.Phi = function (x, nstep = 10, ...) {
  nstep = abs(as.integer(nstep))
  K=nrow(x)
  p=floor(ncol(x)/K)
  A = array(0, c(K,K,nstep))
  for (i in 1:p){
    A[,,i]=x[,((i-1)*K+1):(i*K)]
  }
  
  Phi = array(0, dim = c(K, K, nstep + 1))
  Phi[, , 1] = diag(K)
  Phi[, , 2] = Phi[, , 1] %*% A[, , 1]
  if (nstep > 1) {
    for (i in 3:(nstep + 1)) {
      tmp1 = Phi[, , 1] %*% A[, , i - 1]
      tmp2 = matrix(0, nrow = K, ncol = K)
      idx = (i - 2):1
      for (j in 1:(i - 2)) {
        tmp2 = tmp2 + Phi[, , j + 1] %*% A[, , idx[j]]
      }
      Phi[, , i] = tmp1 + tmp2
    }
  }
  return(Phi)
}
tvp.gfevd = function(model, Sigma, n.ahead=10,normalize=TRUE,standardize=TRUE) {
  A = tvp.Phi(model, (n.ahead-1))
  Sigma = Sigma
  gi = array(0, dim(A))
  sigmas = sqrt(diag(Sigma))
  for (j in 1:dim(A)[3]) {
    gi[,,j] = t(A[,,j]%*%Sigma%*%MASS::ginv(diag(sqrt(diag(Sigma)))))
  }
  if (standardize==TRUE){
    girf=array(NA, c(dim(gi)[1],dim(gi)[2], (dim(gi)[3])))
    for (i in 1:dim(gi)[3]){
      girf[,,i]=((gi[,,i])%*%MASS::ginv(diag(diag(gi[,,1]))))
    }
    gi=girf
  }
  
  num = apply(gi^2,1:2,sum)
  den = c(apply(num,1,sum))
  fevd = t(num)/den
  nfevd = fevd
  if (normalize==TRUE) {
    fevd=(fevd/apply(fevd, 1, sum))
  } else {
    fevd=(fevd)
  }
  return = list(fevd=fevd, girf=gi, nfevd=nfevd)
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

# path = file.path(file.choose())
DATA = read.csv('D:\\multilayer\\thesis\\QVAR_CDS\\data and code\\original_data\\kurtosis2.csv')
DATE = as.Date(as.character(DATA[,1]))
Y = DATA[1:630, 2:(ncol(DATA) - 4)]
k = ncol(Y)

### STATIC CONNECTEDNESS APPROACH
# library("quantreg")
quantile = 0.05
nlag = 4 # VAR(4)
nfore = 10 # 10-step ahead forecast
qvar_full = QVAR(Y, p=nlag, quantile=quantile)
CV_full = tvp.gfevd(qvar_full$B, qvar_full$Q, n.ahead=nfore)$fevd
rownames(CV_full)=colnames(CV_full)=colnames(Y)
result = DCA(CV_full)
print(result)
write.csv(DCA(CV_full)$TO, "D:\\multilayer\\thesis\\QVAR_CDS\\TO.csv")
write.csv(DCA(CV_full)$FROM, "D:\\multilayer\\thesis\\QVAR_CDS\\FROM.csv")
write.csv(DCA(CV_full)$NET, "D:\\multilayer\\thesis\\QVAR_CDS\\NET.csv")
print(DCA(CV_full)$TCI)

npso <- DCA(CV_full)$NPSO
npso[npso < 0] <- 0
npso = t(npso)
write.csv(npso, paste("D:\\multilayer\\thesis\\QVAR_CDS\\result\\kurtosis\\NPSO_", quantile, '.csv', sep=''))

### DYNAMIC CONNECTEDNESS APPROACH
quantile = 0.05
t = nrow(Y)
space = 104 + nlag # 200 days rolling window estimation
CV = array(NA, c(k, k, (t-space)))
colnames(CV) = rownames(CV) = colnames(Y)
for (i in 1:(t-space)) {
  qvar = QVAR(Y[i:(space+i-1),], p=nlag, quantile=quantile)
  CV[,,i] = tvp.gfevd(qvar$B, qvar$Q, n.ahead=nfore)$fevd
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
print(net)
# write.csv(total, "D:\\multilayer\\thesis\\QVAR_CDS\\total.csv")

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
# write.csv(total, "D:\\multilayer\\thesis\\QVAR_CDS\\total.csv")
### AVERAGE DYNAMIC CONNECTEDNESS TABLE
print(DCA(ct/100)$ALL)
write.csv(DCA(ct/100)$ALL, "D:\\multilayer\\thesis\\QVAR_CDS\\ALL.csv")
ADCT=DCA(ct/100)$ALL# SPILLOVER MATRIX
# write.csv(net, paste("D:\\multilayer\\thesis\\QVAR_CDS\\result\\kurtosis\\NET_", quantile, ".csv", sep=""))


### 动态分位数
for (i in seq(0.05, 0.95, by = 0.05)) {
  quantile = i
  print(quantile)
  t = nrow(Y)
  space = 104 + nlag # 200 days rolling window estimation
  CV = array(NA, c(k, k, (t-space)))
  colnames(CV) = rownames(CV) = colnames(Y)
  for (i in 1:(t-space)) {
    qvar = QVAR(Y[i:(space+i-1),], p=nlag, quantile=quantile)
    CV[,,i] = tvp.gfevd(qvar$B, qvar$Q, n.ahead=nfore)$fevd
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
  write.csv(net, paste("D:\\multilayer\\thesis\\QVAR_CDS\\result\\kurtosis_CDS\\NET_", quantile, '.csv', sep=''))
}





