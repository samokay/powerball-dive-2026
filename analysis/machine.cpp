#include <iostream>
#include <random>
#include <array>
#include <fstream>
#include <cmath>
using namespace std;
int main(){
 ifstream in("work/input.txt");
 int n[3];for(auto& x:n)in>>x;
 mt19937 rng(192020);
 uniform_int_distribution<int> white(0,68),red(0,25);
 const int trials=50000;
 double obs[2][3]={};int hits[2][3]={};
 for(int rep=0;rep<=trials;rep++){
  int count[3][95]={};
  for(int g=0;g<3;g++)for(int i=0;i<n[g];i++){
   int w[5];
   for(int j=0;j<5;j++){
    int v;
    if(rep==0){in>>v;v--;}
    else{
     do{v=white(rng);}while(find(w,w+j,v)!=w+j);
    }
    w[j]=v;count[g][v]++;
   }
   int v;if(rep==0){in>>v;v--;}else v=red(rng);
   count[g][69+v]++;
  }
  for(int col=0;col<2;col++){
   double p=col?1./26:5./69;
   double stats[3]={};
   for(int j=col?69:0;j<(col?95:69);j++){
    double before=count[0][j]*1./n[0],after=(count[1][j]+count[2][j])*1./(n[1]+n[2]);
    stats[0]+=(before-after)*(before-after);
    stats[1]+=(after-p)*(after-p);
    stats[2]+=(count[1][j]-p*n[1])*(count[2][j]-p*n[2]);
   }
   for(int t=0;t<3;t++){
    if(!rep)obs[col][t]=stats[t];
    else if(stats[t]>=obs[col][t]-1e-12)hits[col][t]++;
   }
  }
 }
 for(int col=0;col<2;col++)for(int t=0;t<3;t++)cout<<col<<" "<<t<<" "<<obs[col][t]<<" "<<(hits[col][t]+1.)/(trials+1)<<endl;
}
