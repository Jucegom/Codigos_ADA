#define main benchmark_main
#include "sort.cpp"
#undef main
int main(){vector<double> sample={100,0,1.25,0,1.25,99.99,0.01,100};auto expected=sample;sort(expected.begin(),expected.end());for(auto fn:{bubble,merge_sort,tree_sort,heap_sort,counting_sort}){auto a=sample;fn(a);if(a!=expected)return 1;vector<double> b;fn(b);if(!b.empty())return 2;}cout<<"5 pruebas C++ correctas\n";}
