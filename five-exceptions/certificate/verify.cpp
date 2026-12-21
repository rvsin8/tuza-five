// Independent preorder proof checker. Reads the uncompressed certificate on stdin.
// No solver data, graph lists or search heuristics. Invalid claims throw.
#include <algorithm>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;

long long lineNumber=0;
void check(bool x) {
    if(!x) throw runtime_error("bad proof at line "+to_string(lineNumber));
}
string colours(int code) {
    string s;
    for(char c='a';c<='e';c++,code/=2) if(code%2) s+=c;
    return s;
}
bool meet(const string& a,const string& b) {
    return a.find_first_of(b)!=string::npos;
}

struct Frame {
    int packing,cover,singles;
    vector<string> support;
    bool link[26][26]{};
    Frame(int a,int t,int k):packing(a),cover(t),singles(k) {
        for(int i=0;i<k;i++) support.push_back(string(1,'a'+i));
        if(t==4) for(int i=k;i<5;i++) for(int j=i+1;j<5;j++)
            support.push_back(string(1,'a'+i)+char('a'+j));
    }
    int deg(int i) const {
        return count(link[i],link[i]+26,true);
    }
    // Enumerate partitions of remaining groups into singleton groups
    // or linked pairs. A cover can always be made such a partition.
    bool coverRest(vector<int> left,int budget) const {
        if(left.empty()) return true;
        if(!budget) return false;
        int v=left.back(); left.pop_back();
        if(coverRest(left,budget-1)) return true;
        for(size_t i=0;i<left.size();i++) if(link[left[i]][v]) {
            auto rest=left;
            rest.erase(rest.begin()+i);
            if(coverRest(rest,budget-1)) return true;
        }
        return false;
    }
    // Enumerate the possible witnesses on each cycle side. Each link
    // has a unique name, distinct from any colour. Permit nonadjacent
    // steps in a pentagon to carry the same colour.
    bool cycle(const vector<int>& q,size_t i=0,char first=0,char last=0) const {
        if(i==q.size()) return first!=last;
        int x=q[i],y=q[(i+1)%q.size()];
        string choices;
        for(char c:support[x]) if(support[y].find(c)!=string::npos) choices+=c;
        if(link[x][y]) choices+=char('A'+i);
        for(char c:choices) if(c!=last && cycle(q,i+1,i?first:c,c)) return true;
        return false;
    }
    void verify() {
        string row;
        lineNumber++;
        check(bool(getline(cin,row))&&!row.empty());
        const char kind=row[0];
        if(kind=='C') {
            string paid=row.substr(1);
            check(int(paid.size())<cover);
            check(paid.find_first_not_of("abcde")==string::npos);
            vector<int> left;
            for(int i=0;i<int(support.size());i++)
                if(!meet(paid,support[i])) left.push_back(i);
            check(coverRest(left,cover-1-int(paid.size())));
            // A new group avoiding all paid colours is necessary.
            for(int code=1;code<=31;code++) {
                string s=colours(code);
                if(meet(s,paid)) continue;
                if(s.size()==1 && s[0]>='a'+singles) continue;
                check(support.size()<26);
                support.push_back(s);
                verify();
                support.pop_back();
            }
            return;
        }
        vector<int> ix;
        for(size_t i=1;i<row.size();i++) {
            int v=row[i]-'a';
            check(v>=0 && v<int(support.size()));
            check(find(ix.begin(),ix.end(),v)==ix.end());
            ix.push_back(v);
        }
        if(kind=='I') {
            check(int(ix.size())==packing+1 && is_sorted(ix.begin(),ix.end()));
            for(int x:ix) for(int y:ix) if(x<y)
                check(!meet(support[x],support[y])&&!link[x][y]);
            // An independent tuple in the partial record must acquire a link.
            for(int x:ix) for(int y:ix)
                if(x<y && deg(x)<2 && deg(y)<2) {
                    link[x][y]=link[y][x]=true;
                    verify();
                    link[x][y]=link[y][x]=false;
                }
            return;
        }
        check(cover==packing+2);
        check((kind=='T'&&ix.size()==6) || (kind=='P'&&packing==3&&ix.size()==8));
        check(cycle(vector<int>(ix.begin(),ix.begin()+3)));
        check(cycle(vector<int>(ix.begin()+3,ix.end())));
    }
};
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    for(int k=0;k<=5;k++) Frame(2,4,k).verify();
    Frame(2,5,5).verify();
    Frame(3,5,5).verify();
    check(cin.peek()==char_traits<char>::eof());
    cout<<"PASS 8 trees, "<<lineNumber<<" nodes\n";
}
