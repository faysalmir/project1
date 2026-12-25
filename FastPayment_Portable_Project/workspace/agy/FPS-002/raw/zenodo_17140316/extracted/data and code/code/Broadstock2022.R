
library(ConnectednessApproach)
# library(tidyverse)
library(knitr)
library(zoo)


### Example

data("bcg2022")

NAMES = colnames(bcg2022)
k = ncol(bcg2022)
Y = bcg2022[-1,]
for (i in 1:k) {
  Y[,i] = 100*diff(log(as.numeric(bcg2022[,i])))
}

# SUMMARY STATISTICS
kable(SummaryStatistics(Y, correlation="pearson"))


#####
nlag = 1
nfore = 20
prior = BayesPrior(Y, nlag=nlag)
fit = TVPVAR(Y, configuration=list(l=c(0.99,0.99), nlag=nlag, prior=prior))
dca = TimeConnectedness(Phi=fit$B_t, Sigma=fit$Q_t, nfore=nfore, corrected=TRUE)
kable(dca$TABLE)

#####
k = 4
y = Y[,1:k]
date = index(y)
Q_t = fit$Q_t[1:k,1:k,]
R_t = ConditionalCorrelation(Q_t)
C_t = dca$PCI[1:k,1:k,]

# Minimum Variance Portfolio
mvp = MinimumConnectednessPortfolio(y, Q_t)
kable(mvp$TABLE)

#####
mcp = MinimumConnectednessPortfolio(y, R_t)
kable(mcp$TABLE)

mpc = MinimumConnectednessPortfolio(y, C_t)
kable(mpc$TABLE)




### CDS return
CDS_data = read.csv.zoo("D:\\multilayer\\thesis\\QVAR_CDS\\data and code\\original_data\\return.csv")
CDS_return = as.matrix(CDS_data[, 11:14])
# print(class(CDS_data))
NAMES = colnames(CDS_data)
k = ncol(CDS_data)
Y <- CDS_data
# SUMMARY STATISTICS
kable(SummaryStatistics(Y, correlation="pearson"))
#####
nlag = 1
nfore = 20
prior = BayesPrior(Y, nlag=nlag)
fit = TVPVAR(Y, configuration=list(l=c(0.99,0.99), nlag=nlag, prior=prior))
dca = TimeConnectedness(Phi=fit$B_t, Sigma=fit$Q_t, nfore=nfore, corrected=TRUE)
kable(dca$TABLE)

y = Y[, 11:14]
date = index(y)
Q_t = fit$Q_t[11:14, 11:14,]
R_t = ConditionalCorrelation(Q_t)
C_t = dca$PCI[11:14, 11:14,]
mpc1 = MinimumConnectednessPortfolio(y, C_t)

### CDS
CDS_data = read.csv.zoo("D:\\multilayer\\thesis\\QVAR_CDS\\data and code\\original_data\\volatility.csv")
# print(class(CDS_data))
NAMES = colnames(CDS_data)
k = ncol(CDS_data)
Y <- CDS_data
# SUMMARY STATISTICS
kable(SummaryStatistics(Y, correlation="pearson"))
#####
nlag = 1
nfore = 20
prior = BayesPrior(Y, nlag=nlag)
fit = TVPVAR(Y, configuration=list(l=c(0.99,0.99), nlag=nlag, prior=prior))
dca = TimeConnectedness(Phi=fit$B_t, Sigma=fit$Q_t, nfore=nfore, corrected=TRUE)
kable(dca$TABLE)

y = Y[, 11:14]
date = index(y)
Q_t = fit$Q_t[11:14, 11:14,]
R_t = ConditionalCorrelation(Q_t)
C_t = dca$PCI[11:14, 11:14,]
mpc2 = MinimumConnectednessPortfolio(y, C_t)

# skewness
CDS_data = read.csv.zoo("D:\\multilayer\\thesis\\QVAR_CDS\\data and code\\original_data\\skewness.csv")
# print(class(CDS_data))
NAMES = colnames(CDS_data)
k = ncol(CDS_data)
Y <- CDS_data
# SUMMARY STATISTICS
kable(SummaryStatistics(Y, correlation="pearson"))
#####
nlag = 1
nfore = 20
prior = BayesPrior(Y, nlag=nlag)
fit = TVPVAR(Y, configuration=list(l=c(0.99,0.99), nlag=nlag, prior=prior))
dca = TimeConnectedness(Phi=fit$B_t, Sigma=fit$Q_t, nfore=nfore, corrected=TRUE)
kable(dca$TABLE)

y = Y[, 11:14]
date = index(y)
Q_t = fit$Q_t[11:14, 11:14,]
R_t = ConditionalCorrelation(Q_t)
C_t = dca$PCI[11:14, 11:14,]
mpc3 = MinimumConnectednessPortfolio(y, C_t)

# kurtosis
CDS_data = read.csv.zoo("D:\\multilayer\\thesis\\QVAR_CDS\\data and code\\original_data\\kurtosis2.csv")
# print(class(CDS_data))
NAMES = colnames(CDS_data)
k = ncol(CDS_data)
Y <- CDS_data
# SUMMARY STATISTICS
kable(SummaryStatistics(Y, correlation="pearson"))
#####
nlag = 1
nfore = 20
prior = BayesPrior(Y, nlag=nlag)
fit = TVPVAR(Y, configuration=list(l=c(0.99,0.99), nlag=nlag, prior=prior))
dca = TimeConnectedness(Phi=fit$B_t, Sigma=fit$Q_t, nfore=nfore, corrected=TRUE)
kable(dca$TABLE)

y = Y[, 11:14]
date = index(y)
Q_t = fit$Q_t[11:14, 11:14,]
R_t = ConditionalCorrelation(Q_t)
C_t = dca$PCI[11:14, 11:14,]
mpc4 = MinimumConnectednessPortfolio(y, C_t)


# 画图
portfolio_weights <- as.matrix(mpc2$portfolio_weights)
result <- rowSums(portfolio_weights * CDS_return)
result_matrix <- matrix(result, ncol = 1)
cumulative_portfolio_return2 <- cumsum(result_matrix)

portfolio_weights <- as.matrix(mpc3$portfolio_weights)
result <- rowSums(portfolio_weights * CDS_return)
result_matrix <- matrix(result, ncol = 1)
cumulative_portfolio_return3 <- cumsum(result_matrix)

portfolio_weights <- as.matrix(mpc4$portfolio_weights)
result <- rowSums(portfolio_weights * CDS_return)
result_matrix <- matrix(result, ncol = 1)
cumulative_portfolio_return4 <- cumsum(result_matrix)


par(mfrow=c(1,1))
plot(date[0:631], mpc1$cumulative_portfolio_return[0:631], type="l", las=1, xaxs="i", xlab="", ylab="", col="steelblue4", ylim=c(0, 120))
grid(NA, NULL); abline(h=0, lty=3)
lines(date[0:631], cumulative_portfolio_return2[0:631], col="steelblue1")
lines(date[0:631], cumulative_portfolio_return3[0:631], col="orange")
lines(date[0:631], cumulative_portfolio_return4[0:631], col="red")
legend("topleft", c("MCoP_Return","MCoP_Vol","MCoP_Skew", "MCoP_Kurt"), fill=c("steelblue4", "steelblue1", "orange", "red"), bty="n", cex=0.6)

write.csv(mpc1$TABLE,'D:\\multilayer\\thesis\\QVAR_CDS\\mpc_return.csv')
write.csv(mpc2$TABLE,'D:\\multilayer\\thesis\\QVAR_CDS\\mpc_vol.csv')
write.csv(mpc3$TABLE,'D:\\multilayer\\thesis\\QVAR_CDS\\mpc_skew.csv')
write.csv(mpc4$TABLE,'D:\\multilayer\\thesis\\QVAR_CDS\\mpc_kurt.csv')

# 时序
par(mfcol=c(4,4), oma=c(.5,.75,0,0)+0.1, mar=c(.5,.5,.5,.5)+1, mgp=c(.5, .5, 0))
for (i in 1:4) {
  plot(date, mpc1$portfolio_weights[,i], type="l", las=1, ylim=c(0,1), xaxs="i", xlab="", ylab="", col="steelblue4", main=paste("MCoP Return", NAMES[i+10])); grid(NA, NULL)
  plot(date, mpc2$portfolio_weights[,i], type="l", las=1, ylim=c(0,1), xaxs="i", xlab="", ylab="", col="steelblue4", main=paste("MCoP Vol", NAMES[i+10])); grid(NA, NULL)
  plot(date, mpc3$portfolio_weights[,i], type="l", las=1, ylim=c(0,1), xaxs="i", xlab="", ylab="", col="steelblue4", main=paste("MCoP Skew",NAMES[i+10])); grid(NA, NULL)
  plot(date, mpc4$portfolio_weights[,i], type="l", las=1, ylim=c(0,1), xaxs="i", xlab="", ylab="", col="steelblue4", main=paste("MCoP Kurt",NAMES[i+10])); grid(NA, NULL)
  }



# Minimum Variance Portfolio
# mvp = MinimumConnectednessPortfolio(y, Q_t)
# kable(mvp$TABLE)
# write.csv(mvp$TABLE,'D:\\multilayer\\thesis\\QVAR_CDS\\mvp_skew.csv')

#####
# mcp = MinimumConnectednessPortfolio(y, R_t)
# kable(mcp$TABLE)
#write.csv(mcp$TABLE,'D:\\multilayer\\thesis\\QVAR_CDS\\mcp_skew.csv')

# mpc = MinimumConnectednessPortfolio(y, C_t)
# kable(mpc$TABLE)
# write.csv(mpc$TABLE,'D:\\multilayer\\thesis\\QVAR_CDS\\mpc_return.csv')



#####
k = 14
y = Y[,11:k]
date = index(y)
Q_t = fit$Q_t[11:k,11:k,]
R_t = ConditionalCorrelation(Q_t)
C_t = dca$PCI[11:k,11:k,]

# Minimum Variance Portfolio
mvp = MinimumConnectednessPortfolio(y, Q_t)
kable(mvp$TABLE)
write.csv(mvp$TABLE,'D:\\multilayer\\thesis\\QVAR_CDS\\mvp.csv')

#####
mcp = MinimumConnectednessPortfolio(y, R_t)
kable(mcp$TABLE)
write.csv(mcp$TABLE,'D:\\multilayer\\thesis\\QVAR_CDS\\mcp.csv')

mpc = MinimumConnectednessPortfolio(y, C_t)
kable(mpc$TABLE)
write.csv(mpc$TABLE,'D:\\multilayer\\thesis\\QVAR_CDS\\mpc.csv')

# Cumulative Returns
# jpeg("D:\\multilayer\\thesis\\QVAR_CDS\\hedge_inner_cumuprofit.jpeg")
par(mfrow=c(1,1))
plot(date[0:633], mcp$cumulative_portfolio_return[0:633], type="l", las=1, xaxs="i", xlab="", ylab="", col="red")
grid(NA, NULL); abline(h=0, lty=3)
lines(date[0:633], mpc$cumulative_portfolio_return[0:633], col="steelblue1")
lines(date[0:633], mvp$cumulative_portfolio_return[0:633], col="steelblue4")
legend("topleft", c("MVP","MCP","MCoP"), fill=c("steelblue4", "red", "steelblue1"), bty="n")
# dev.off()

# 时序
par(mfcol=c(3,4), oma=c(.5,.75,0,0)+0.1, mar=c(.5,.5,.5,.5)+1, mgp=c(.5, .5, 0))
for (i in 1:4) {
  plot(date, mvp$portfolio_weights[,i], type="l", las=1, ylim=c(0,0.8), xaxs="i", xlab="", ylab="", col="steelblue4", main=paste("MVP", NAMES[i+10])); grid(NA, NULL)
  plot(date, mcp$portfolio_weights[,i], type="l", las=1, ylim=c(0,0.8), xaxs="i", xlab="", ylab="", col="steelblue4", main=paste("MCP", NAMES[i+10])); grid(NA, NULL)
  plot(date, mpc$portfolio_weights[,i], type="l", las=1, ylim=c(0,0.8), xaxs="i", xlab="", ylab="", col="steelblue4", main=paste("MCoP",NAMES[i+10])); grid(NA, NULL)
}


# bivariate portfolio
bpw = BivariatePortfolio(y, Q_t)
kable(bpw$TABLE)
write.csv(bpw$TABLE, "D:\\multilayer\\thesis\\QVAR_CDS\\Bivariate_portfolio.csv")

hr = HedgeRatio(y, Q_t)
kable(hr$TABLE)
write.csv(hr$TABLE, "D:\\multilayer\\thesis\\QVAR_CDS\\hedge_ratio.csv")

par(mfcol=c(3,2), oma=c(.5,.75,0,0)+0.1, mar=c(.5,.5,.5,.5)+1, mgp=c(.5, .5, 0))
for (i in 1:4) {
  for (j in 1:4) {
    if (i>j) {
      plot(date, bpw$portfolio_weights[i,j,], type="l", las=1, ylim=c(0,1), xaxs="i", xlab="", ylab="", col="steelblue4", main=paste0(NAMES[j+10], '-', NAMES[i+10]))
      grid(NA, NULL); box(); abline(h=0, lty=3)
    }
  }
}







