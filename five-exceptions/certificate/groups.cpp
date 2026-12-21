// Search for a counterexample to the five-colour group lemma, a = 2,3.
// An explored state records only some of the groups and forced links.
// Each colour set is a nonzero 5-bit integer. Potential multiplicities of
// identical sets are unrestricted. Number the groups in discovery order.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
#include <fstream>
using namespace std;

int sizeOf(int x) { return __builtin_popcount((unsigned)x); }
int first(int x) { return __builtin_ctz((unsigned)x); }
int bit(int i) { return 1<<i; }

ofstream out;
void indices(int mask) {
    for(int m=mask;m;m&=m-1) out.put(char('a'+first(m)));
}
struct Search {
    mutable int path[5]{};
    int a, t, k; // packing upper bound, cover lower bound, singleton colours
    int S[32]{}, links[32]{}, n=0;
    long long nodes=0, twoTriangles=0, pentagon=0, impossible=0;
    int largest=0;
    Search(int a_,int t_,int k_) : a(a_), t(t_), k(k_) {
        for(int i=0;i<k;i++) S[n++]=bit(i);
        if(t==4) for(int i=k;i<5;i++) for(int j=i+1;j<5;j++)
            S[n++]=bit(i)|bit(j);
    }
    bool adjacent(int i, int j) const {
        return (S[i]&S[j]) || (links[i]&bit(j));
    }
    // Each traversed link gets its own distinct resource ID (bits above 4).
    int resources(int i, int j, int id) const {
        return (S[i]&S[j]) | ((links[i]&bit(j)) ? bit(id) : 0);
    }
    bool triangle(int i, int j, int k) const {
        int p=resources(i,j,5), q=resources(j,k,6), r=resources(i,k,7);
        // Hall's theorem for three sets.
        return p && q && r && sizeOf(p|q)>=2 && sizeOf(q|r)>=2
               && sizeOf(p|r)>=2 && sizeOf(p|q|r)>=3;
    }
    bool extend5(int mask, int i, int start, int previous,
                 int starting, int count) const {
        path[count-1]=i;
        if(count==5) return resources(i,start,10)&~(previous|starting);
        for(int x=mask;x;x&=x-1) {
            int j=first(x);
            for(int p=resources(i,j,5+count)&~previous;p;p&=p-1) {
                int r=p&-p;
                if(extend5(mask^bit(j),j,start,r,count==1?r:starting,count+1))
                    return true;
            }
        }
        return false;
    }
    bool has5(int mask) const {
        while(sizeOf(mask)>=5) {
            int i=first(mask);
            mask^=bit(i);
            if(extend5(mask,i,i,0,0,1)) return true;
        }
        return false;
    }
    // Cover leftover vertices by <=d singleton groups or recorded links.
    bool pairs(int mask, int d) const {
        if(sizeOf(mask)<=d) return true;
        if(sizeOf(mask)>2*d) return false;
        int i=first(mask);
        mask^=bit(i);
        if(pairs(mask,d-1)) return true;
        for(int x=links[i]&mask;x;x&=x-1)
            if(pairs(mask^(x&-x),d-1)) return true;
        return false;
    }
    bool cover(int colours) const {
        int left=0;
        for(int i=0;i<n;i++) if(!(S[i]&colours)) left|=bit(i);
        return pairs(left,t-1-sizeOf(colours));
    }
    void visit() {
        if(n>=30) throw runtime_error("storage limit reached");
        largest=max(largest,n);
        nodes++;
        int full=bit(n)-1, later[32];
        vector<int> triangles;
        int free=0;
        for(int i=0;i<n;i++) {
            if(sizeOf(links[i])<2) free|=bit(i);
            later[i]=0;
            for(int j=i+1;j<n;j++) if(!adjacent(i,j)) later[i]|=bit(j);
        }
        if(t==a+2) {
            for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) if(adjacent(i,j))
                for(int v=j+1;v<n;v++) if(triangle(i,j,v)) {
                    int tri=bit(i)|bit(j)|bit(v);
                    for(int old:triangles) if(!(tri&old)) {
                        out.put('T');
                        indices(old);
                        indices(tri);
                        out.put('\n');
                        twoTriangles++;
                        return;
                    }
                    triangles.push_back(tri);
                }
        }
        // Select an independent (a+1)-set with fewest free vertices.
        // Its only possible new links join two of these free vertices.
        int few=7, choice=0, selected=0;
        for(int i=0;i<n;i++) for(int j=later[i];j;j&=j-1)
        for(int v=later[first(j)]&later[i];v;v&=v-1) {
            int triple=bit(i)|(j&-j)|(v&-v);
            if(a==2) {
                int candidate=triple, u=candidate&free;

                if(sizeOf(u)<few) { few=sizeOf(u); choice=u; selected=candidate; }
            } else {
                for(int w=later[first(v)]&later[first(j)]&later[i];w;w&=w-1) {
                    int candidate=triple|(w&-w), u=candidate&free;

                    if(sizeOf(u)<few) { few=sizeOf(u); choice=u; selected=candidate; }
                }
            }
        }
        if(selected) {
            out.put('I');
            indices(selected);
            out.put('\n');
            if(few<2) { impossible++; return; }
            for(int u=choice;u;u&=u-1) for(int v=u&(u-1);v;v&=v-1) {
                int i=first(u), j=first(v);
                links[i]|=bit(j);
                links[j]|=bit(i);
                visit();
                links[i]^=bit(j);
                links[j]^=bit(i);
            }
            return;
        }
        if(a==3) for(int tri:triangles) if(has5(full^tri)) {
            out.put('P');
            indices(tri);
            for(int v:path) out.put(char('a'+v));
            out.put('\n');
            pentagon++;
            return;
        }
        // Only one cheap partial cover is needed. Every completion must
        // contain some as-yet unseen group avoiding its paid colours.
        for(int count=t-1;count>=0;count--) for(int mask=0;mask<32;mask++)
        if(sizeOf(mask)==count && cover(mask)) {
            out.put('C');
            indices(mask);
            out.put('\n');
            bool any=false;
            for(int w=1;w<32;w++) if(!(w&mask)&&(sizeOf(w)>1 || w<bit(k))) {
                any=true;
                S[n++]=w;
                visit();
                n--;
            }
            if(!any) throw runtime_error("unexpected empty choices");
            return;
        }
        throw runtime_error("unresolved case");
    }
    void report() const {
        cout<<a<<" "<<t<<" "<<k<<" "<<nodes<<" "<<twoTriangles<<" "
            <<pentagon<<" "<<impossible<<" "<<largest<<'\n';
    }
};
int main(int argc,char** argv) {
    if(argc!=2) throw runtime_error("give certificate output file");
    out.exceptions(ios::failbit|ios::badbit);
    out.open(argv[1],ios::binary);
    cout<<"a t k nodes two_triangles triangle_pentagon impossible max_groups\n";
    for(int t=4;t<=5;t++) for(int a=2;a<=t-2;a++)
        for(int k=(t==4?0:5);k<=5;k++) {
            Search search(a,t,k);
            search.visit();
            search.report();
        }
    out.close();
}
