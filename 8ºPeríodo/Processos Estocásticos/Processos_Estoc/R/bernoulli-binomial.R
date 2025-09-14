# Gerando uma Bernoulli
N <- 100
rbernoulli<- function(nc,p)
{
  
  u<-runif(nc)
  x<- (u>1-p)*1
  
}

random_bernoulli <- runif(1.0, 0.0, 1.0)

amostra_bernou <- rbernoulli(N,random_bernoulli)

barplot(table(amostra_bernou), col = rainbow(3))

# Gerando uma binomial
rbinomial<-function(nc,n,p)
{
  X<-c(1:nc)
  for (i in 1:nc)
  {
    X[i]<-sum(rbernoulli(nc,p))
  }
  X
}


amostra_binom <- rbinomial(30, 10, amostra_bernou)


barplot(table(amostra_binom), col = rainbow(10))
