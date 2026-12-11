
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
//#define size(x) (ll)x.size()
#define all(x) x.begin(), x.end()

void solve() {
    int n; 
    cin >> n;
    vecint arr;
    map<int,int, greater <int>> m;
    vecint res;
    
    for (int i = 0; i < n; i++) {
        int num;
        cin >> num; 
        arr.pb(num);
        m[num] ++;
    }
   
    while (res.size() < n) {
        for( auto& [value, count] : m) {
            if (count > 0) {
                res.pb(value);
                count--;

            }
        }
    }
    

    for (auto& x: res) {
        cout << x << " ";
    }









}
int main() {
    cin.tie(0);
    cout.tie(0);
    ios_base::sync_with_stdio(0);

    int t;
    cin >>t;

    while (t--) {
        solve();
        cout << endl;
    }


}
