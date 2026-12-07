#include <algorithm>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <random>
#include <stdexcept>
#include <string>
#include <vector>
#include <sys/resource.h>
using namespace std;
using I = int64_t;
using Clock = chrono::steady_clock;

template<class T> T quickselect(vector<T>& a, size_t k) {
    if(k==0 || k>a.size()) throw invalid_argument("k fuera de rango");
    int64_t lo=0, hi=a.size()-1, target=k-1;
    while(lo<hi){
        T pivot=a[(lo+hi)/2]; int64_t i=lo,j=hi;
        while(i<=j){
            while(a[i]<pivot) ++i;
            while(a[j]>pivot) --j;
            if(i<=j) swap(a[i++],a[j--]);
        }
        if(target<=j) hi=j;
        else if(target>=i) lo=i;
        else return a[target];
    }
    return a[lo];
}
struct Matrix {
    int n; bool flat; vector<I> v; vector<vector<I>> rows;
    Matrix(int n,bool flat):n(n),flat(flat){
        if(flat) v.resize(size_t(n)*n); else rows.assign(n,vector<I>(n));
    }
    I& at(int i,int j){return flat?v[size_t(i)*n+j]:rows[i][j];}
    I at(int i,int j) const {return flat?v[size_t(i)*n+j]:rows[i][j];}
};
Matrix traditional(const Matrix&a,const Matrix&b){
    int n=a.n; Matrix c(n,a.flat);
    for(int i=0;i<n;++i) for(int j=0;j<n;++j){
        I s=0; for(int k=0;k<n;++k) s+=a.at(i,k)*b.at(k,j); c.at(i,j)=s;
    } return c;
}
Matrix add(const Matrix&a,const Matrix&b,int sign=1){
    Matrix c(a.n,a.flat);
    for(int i=0;i<a.n;++i) for(int j=0;j<a.n;++j) c.at(i,j)=a.at(i,j)+sign*b.at(i,j);
    return c;
}
Matrix block(const Matrix&a,int r,int c){
    int h=a.n/2; Matrix b(h,a.flat);
    for(int i=0;i<h;++i) for(int j=0;j<h;++j) b.at(i,j)=a.at(r*h+i,c*h+j);
    return b;
}
Matrix strassen(const Matrix&a,const Matrix&b){
    if(a.n<=32) return traditional(a,b);
    auto a11=block(a,0,0),a12=block(a,0,1),a21=block(a,1,0),a22=block(a,1,1);
    auto b11=block(b,0,0),b12=block(b,0,1),b21=block(b,1,0),b22=block(b,1,1);
    auto m1=strassen(add(a11,a22),add(b11,b22));
    auto m2=strassen(add(a21,a22),b11);
    auto m3=strassen(a11,add(b12,b22,-1));
    auto m4=strassen(a22,add(b21,b11,-1));
    auto m5=strassen(add(a11,a12),b22);
    auto m6=strassen(add(a21,a11,-1),add(b11,b12));
    auto m7=strassen(add(a12,a22,-1),add(b21,b22));
    int h=a.n/2; Matrix c(a.n,a.flat);
    for(int i=0;i<h;++i) for(int j=0;j<h;++j){
        I p=m1.at(i,j),q=m2.at(i,j),r=m3.at(i,j),s=m4.at(i,j),t=m5.at(i,j),u=m6.at(i,j),v=m7.at(i,j);
        c.at(i,j)=p+s-t+v; c.at(i,j+h)=r+t; c.at(i+h,j)=q+s; c.at(i+h,j+h)=p-q+r+u;
    } return c;
}
template<class T> double runquick(int n,int k,mt19937& rng){
    vector<T> a(n); iota(a.begin(),a.end(),T(1)); shuffle(a.begin(),a.end(),rng);
    auto start=Clock::now(); auto result=quickselect(a,k); double s=chrono::duration<double>(Clock::now()-start).count();
    if(result!=k) throw runtime_error("resultado incorrecto"); cout<<"resultado: "<<result<<'\n'; return s;
}
int main(int argc,char**argv){
    if(argc<3){cerr<<"Uso: ./practica3 quick n [32|64] [k] o matrix n [2d|flat] [traditional|strassen]\n";return 1;}
    string mode=argv[1]; int n=stoi(argv[2]); mt19937 rng(2026); double s;
    if(mode=="quick"){
        if(n<1 || n>10000000) return 1; int bits=argc>3?stoi(argv[3]):32,k=argc>4?stoi(argv[4]):(n+1)/2;
        if(bits!=32 && bits!=64) return 1;
        s=bits==32?runquick<int32_t>(n,k,rng):runquick<int64_t>(n,k,rng);
    } else if(mode=="matrix"){
        if(n<1 || n>512 || (n&(n-1))) return 1;
        string layout=argc>3?argv[3]:"flat", algo=argc>4?argv[4]:"strassen";
        if((layout!="flat"&&layout!="2d")||(algo!="strassen"&&algo!="traditional")) return 1;
        Matrix a(n,layout=="flat"),b(n,layout=="flat"); uniform_int_distribution<int> d(-9,9);
        for(int i=0;i<n;++i) for(int j=0;j<n;++j){a.at(i,j)=d(rng);b.at(i,j)=d(rng);}
        auto start=Clock::now(); Matrix c=algo=="strassen"?strassen(a,b):traditional(a,b);
        s=chrono::duration<double>(Clock::now()-start).count();
        for(int i:{0,n/2,n-1}){I v=0;for(int k=0;k<n;++k)v+=a.at(i,k)*b.at(k,i);if(v!=c.at(i,i))throw runtime_error("resultado incorrecto");}
        cout<<"C[0,0]: "<<c.at(0,0)<<'\n';
    } else return 1;
    rusage r{}; getrusage(RUSAGE_SELF,&r); cout<<"tiempo_s="<<s<<", pico_RSS_MiB="<<r.ru_maxrss/1024.0<<'\n';
}
