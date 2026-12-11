
#include <bits/stdc++.h>

using namespace std;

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

int sumOfSquares(int val) {
    int res = 0;
    while (true) {
        if (val == 0) {
            break;
        }

        int digit = val%10;
        digit = digit * digit;
        res += digit;
        val = val/10;

    }
    return res;
}

int simulate(int a) {
    vecint arr = {1,4,16,37,58,89,145,42, 20};
    
    for (int i = 0; i < 15; ++i) {
        a = sumOfSquares(a);

    }
    return a;
       
}



int main() {
    int t;
    cin >> t;
    while(t--) {
        int n; 
        cin >> n;
      
        unordered_map<int, int> m;


        for (int i = 0; i < n; ++i) {
            int x;
            cin >> x;
            x = simulate(x);
            
           
            m[x] ++;
        }

        int res = 0;
        for (auto const& p: m) {
            int combintions = p.second  * p.second - p.second;
            combintions = combintions / 2;
            res = res + combintions; 
        }

        cout << res << "\n";
    }
    
}