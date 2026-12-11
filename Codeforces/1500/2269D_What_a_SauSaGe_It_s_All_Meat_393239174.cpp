
#include <bits/stdc++.h>

using namespace std;

inline bool okay(int x) {
        return __builtin_popcount(x) % 2 == 0;
}

typedef long long ll;
typedef vector<int> vecint;
typedef long double ld;
typedef pair<int,int> pii;
typedef pair<ll,ll> pll;

#define F first
#define S second
#define endl '\n'
#define Mp make_pair
#define pb push_back
#define pf push_front
#define size(x) (ll)x.size()
#define all(x) x.begin(), x.end()

int main() {
    int t;
    cin >> t;
    while(t--) {
        int n, q;
        cin >> n;
        cin >> q;

        vecint meep(n+1, 0);
        int countr = 0;
        

        for (int i = 0; i < n; ++i) {
            int a;
            cin >> a;
            if (okay(a)) {
            
             meep[i+1] = 1;
             countr ++;
            }
        }

        cout << countr << endl;
        for (int i = 0; i < q; i++) {
            int qo, q1;
            
            cin >> qo;
            cin >> q1;
            if (meep[qo] == 1) {
                if (!okay(q1)) {
                    meep[qo] = 0;
                    countr--;
                
                }
            }
            else {
                if (okay(q1)) {
                    meep[qo] = 1;
                    countr ++;
                }

            }
            cout << countr << " ";
            
        }

       

    }
}
  