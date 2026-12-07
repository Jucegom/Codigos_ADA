#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
constexpr int K=10001;
void bubble(vector<double>& a){
    for(size_t end=a.size();end>1;--end){
        bool changed=false;
        for(size_t j=1;j<end;++j) if(a[j-1]>a[j]){
            swap(a[j-1],a[j]); changed=true;
        }
        if(!changed) break;
    }
}
void merge_sort(vector<double>& a){
    size_t n=a.size(); vector<double> b(n);
    for(size_t w=1;w<n;w*=2){
        for(size_t l=0;l<n;l+=2*w){
            size_t m=min(l+w,n),r=min(l+2*w,n),i=l,j=m,t=l;
            while(i<m && j<r) b[t++]=a[i]<=a[j]?a[i++]:a[j++];
            while(i<m) b[t++]=a[i++];
            while(j<r) b[t++]=a[j++];
        }
        a.swap(b);
    }
}
struct Node{double x; size_t count=1; int l=-1,r=-1;};
void tree_sort(vector<double>& a){
    vector<Node> t;
    for(double x:a){
        if(t.empty()){t.push_back({x});continue;}
        int p=0;
        while(true){
            if(x==t[p].x){++t[p].count;break;}
            bool left=x<t[p].x;
            int next=left?t[p].l:t[p].r;
            if(next<0){
                int q=int(t.size());
                if(left)t[p].l=q;else t[p].r=q;
                t.push_back({x});break;
            }
            p=next;
        }
    }
    vector<int> s; int p=t.empty()?-1:0; size_t i=0;
    while(p>=0||!s.empty()){
        while(p>=0){s.push_back(p);p=t[p].l;}
        p=s.back();s.pop_back();
        for(size_t j=0;j<t[p].count;++j)a[i++]=t[p].x;
        p=t[p].r;
    }
}
void sift(vector<double>& a,size_t r,size_t end){
    while(2*r+1<end){
        size_t c=2*r+1;
        if(c+1<end&&a[c+1]>a[c])++c;
        if(a[r]>=a[c])break;
        swap(a[r],a[c]);r=c;
    }
}
void heap_sort(vector<double>& a){
    for(size_t i=a.size()/2;i>0;--i)sift(a,i-1,a.size());
    for(size_t end=a.size();end>1;--end){
        swap(a[0],a[end-1]);sift(a,0,end-1);
    }
}
void counting_sort(vector<double>& a){
    vector<size_t> c(K,0);
    for(double x:a)++c[size_t(llround(x*100))];
    size_t i=0;
    for(int k=0;k<K;++k)for(size_t j=0;j<c[k];++j)a[i++]=k/100.0;
}
long hwm(){
    ifstream f("/proc/self/status");string key;long v;
    while(f>>key){if(key=="VmHWM:"){f>>v;return v;}getline(f,key);}
    return -1;
}
int main(int argc,char** argv){
    if(argc!=3)return 2;
    string method=argv[1];size_t n=stoull(argv[2]);
    if(method=="generate"){
        ofstream f("dataset.bin",ios::binary);uint64_t s=42;
        vector<double> b(65536);
        for(size_t i=0;i<n;){size_t m=min(b.size(),n-i);
            for(size_t j=0;j<m;++j){s=s*6364136223846793005ULL+1442695040888963407ULL;b[j]=((s>>32)%K)/100.0;}
            f.write(reinterpret_cast<char*>(b.data()),m*sizeof(double));i+=m;
        }return f?0:3;
    }
    vector<double> a(n);ifstream f("dataset.bin",ios::binary);
    if(!f.read(reinterpret_cast<char*>(a.data()),n*sizeof(double)))return 3;
    long before=hwm();auto start=chrono::steady_clock::now();
    if(method=="Bubble")bubble(a);else if(method=="Merge")merge_sort(a);
    else if(method=="Tree")tree_sort(a);else if(method=="Heap")heap_sort(a);
    else if(method=="Counting")counting_sort(a);else return 2;
    auto stop=chrono::steady_clock::now();long peak=hwm();
    if(!is_sorted(a.begin(),a.end()))return 4;
    cout<<chrono::duration<double>(stop-start).count()<<','<<before<<','<<peak<<'\n';
}
