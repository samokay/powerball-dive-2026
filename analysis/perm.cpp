#include <fstream>
#include <iostream>
#include <map>
#include <vector>
#include <array>
#include <random>
#include <algorithm>
using namespace std;
struct Session {int year, ids[4], draws[5][6];};
int main(){
 ifstream in("work/matrix.txt");
 Session s;vector<Session> rows;
 while(in>>s.year){
  for(auto &v:s.ids)in>>v;
  for(auto &trial:s.draws)for(auto &v:trial)in>>v;
  rows.push_back(s);
 }
 mt19937 gen(20201221);
 for(int focus=0;focus<4;focus++){
  map<pair<int,int>,vector<int>> strata;
  map<int,int> counts;
  vector<int> label;
  for(int i=0;i<rows.size();i++){
   strata[{rows[i].year,rows[i].ids[focus^1]}].push_back(i);
   label.push_back(rows[i].ids[focus]);counts[label.back()]++;
  }
  int hits[3]={};double baseline[3]={};
  for(int rep=0;rep<10000;rep++){
   if(rep)for(auto &[key,indices]:strata){
    for(int j=indices.size()-1;j>0;j--){
     int q=uniform_int_distribution<int>(0,j)(gen);swap(label[indices[j]],label[indices[q]]);
    }
   }
   int freq[3][48][70]={};
   for(int i=0;i<rows.size();i++){
    auto& row=rows[i];int id=label[i];
    for(int trial=0;trial<5;trial++){
     for(int pos=focus<2?0:5;pos<(focus<2?5:6);pos++){
      int ball=row.draws[trial][pos];
      freq[0][id][ball]++;
      if(trial==4)freq[1][id][ball]++;
      if(pos==0)freq[2][id][ball]++;
     }
    }
   }
   for(int m=0;m<(focus<2?3:2);m++){
    double score=0;
    for(auto [id,n]:counts)for(int v=1;v<=(focus<2?69:26);v++){
     double k=freq[m][id][v];score+=k*k/n;
    }
    if(!rep)baseline[m]=score;
    if(score>=baseline[m]-1e-8)hits[m]++;
   }
  }
  cout<<focus;
  for(int m=0;m<(focus<2?3:2);m++)cout<<" "<<hits[m]/10000.;
  cout<<endl;
 }
}
