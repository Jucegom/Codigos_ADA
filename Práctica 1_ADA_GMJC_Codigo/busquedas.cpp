#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <vector>
using I = int64_t;
using V = std::vector<I>;
using Clock = std::chrono::steady_clock;
constexpr I M = 1024;
volatile bool sink;

bool secuencial(const V& a, I x) {
    for (I v : a) if (v == x) return true;
    return false;
}
bool binaria(const V& a, I x) {
    I lo = 0, hi = I(a.size()) - 1;
    while (lo <= hi) {
        I p = lo + (hi-lo)/2;
        if (a[p] == x) return true;
        if (a[p] < x) lo = p+1;
        else hi = p-1;
    }
    return false;
}
bool interpolacion(const V& a, I x) {
    I lo = 0, hi = I(a.size()) - 1;
    while (lo <= hi && a[lo] <= x && x <= a[hi]) {
        if (a[lo] == a[hi]) return a[lo] == x;
        I p = lo + (hi-lo)*(x-a[lo])/(a[hi]-a[lo]);
        if (a[p] == x) return true;
        if (a[p] < x) lo = p+1;
        else hi = p-1;
    }
    return false;
}
struct TablaHash {
    std::array<V,M> buckets;
    static size_t indice(I x) { return size_t((x%M+M)%M); }
    void insertar(I x) { buckets[indice(x)].push_back(x); }
    bool buscar(I x) const {
        for (I v : buckets[indice(x)]) if (v == x) return true;
        return false;
    }
};
double us(Clock::time_point t) {
    return std::chrono::duration<double,std::micro>(Clock::now()-t).count();
}
template<class F> double medir(F f, bool esperado, int lote=1) {
    std::array<double,3> s;
    for (auto& v : s) {
        auto t = Clock::now();
        for (int i=0; i<lote; ++i) {
            asm volatile("" ::: "memory");
            sink = f();
        }
        v = us(t)/lote;
        assert(sink == esperado);
    }
    std::sort(s.begin(),s.end()); return s[1];
}
int main() {
    assert(secuencial(V{1,2},2) && !secuencial(V{},2));
    assert(binaria(V{1,2},2) && !binaria(V{},2));
    assert(interpolacion(V{7,7},7) && !interpolacion(V{},7));
    TablaHash test; test.insertar(2); assert(test.buscar(2));
    std::ofstream out("cpp.csv");
    out << "n,seq_us,bin_us,interp_us,hash_us,sort_bin_us,sort_interp_us,build_us\n";
    out << std::setprecision(10);
    for (I n : {1000,10000,100000,1000000,10000000}) {
        V a(n); std::ifstream in("datos/"+std::to_string(n)+".bin",std::ios::binary);
        in.read(reinterpret_cast<char*>(a.data()),n*sizeof(I)); assert(in);
        double seq = medir([&]{return secuencial(a,-1);},false);
        V b=a; auto t=Clock::now(); std::sort(b.begin(),b.end()); double sort=us(t);
        double bin=medir([&]{return binaria(b,1000000000LL);},false,1000);
        b=a; b[n-2]=1000000000LL; b[n-1]=100000000000000000LL;
        t=Clock::now(); std::sort(b.begin(),b.end()); double sort_i=us(t);
        double inter=medir([&]{return interpolacion(b,1000000000LL);},true);
        V().swap(b);
        for (I& x:a) x*=M;
        t=Clock::now(); TablaHash h; for (I x:a) h.insertar(x); double build=us(t);
        double hash=medir([&]{return h.buscar(-M);},false);
        out<<n<<','<<seq<<','<<bin<<','<<inter<<','<<hash<<','<<sort<<','<<sort_i<<','<<build<<std::endl;
        std::cerr<<n<<" terminado\n";
    }
}
