function factorial(n){
  if(!Number.isInteger(n)||n<0)return NaN;
  let result=1;
  for(let i=2;i<=n;i++)result*=i;
  return result;
}

function combination(n,r){
  if(!Number.isInteger(n)||!Number.isInteger(r)||r<0||r>n)return NaN;
  r=Math.min(r,n-r);
  let result=1;
  for(let i=1;i<=r;i++)result*=((n-r+i)/i);
  return result;
}

function logGamma(z){
  const coefficients=[676.5203681218851,-1259.1392167224028,771.32342877765313,-176.61502916214059,12.507343278686905,-0.13857109526572012,9.9843695780195716e-6,1.5056327351493116e-7];
  if(z<0.5)return Math.log(Math.PI)-Math.log(Math.sin(Math.PI*z))-logGamma(1-z);
  z-=1;
  let x=0.99999999999980993;
  for(let i=0;i<coefficients.length;i++)x+=coefficients[i]/(z+i+1);
  const t=z+coefficients.length-0.5;
  return 0.5*Math.log(2*Math.PI)+(z+0.5)*Math.log(t)-t+Math.log(x);
}
