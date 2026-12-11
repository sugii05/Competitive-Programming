#include <iostream>
#include <vector> 
#include <algorithm>
using namespace std;

using ll = long long;

void solve() {
    int n; 
    cin >> n;
    vector<int> b;
    vector<int> pref;
    

    ll mx = 0;


    for(int i = 0; i < n; i++) {
        int x;
        cin >> x;
        b.push_back(x);

        if (x + i+1 > mx) {
            mx = x + i+1;
        }

        pref.push_back(mx);
      
    }
    
    vector<int> suff(n);

    mx = -10000000;

    for(int i = n-1; i >= 0; i--) {
        int curr = b[i] - (i+1);
        if (curr > mx) {
            mx = curr;
        }
        suff[i] = mx;
  
    }

    int ans = 0;
    for (int m = 1; m < n - 1; m++) {

        ans = max(ans, b[m]+pref[m-1]+suff[m+1]);

        
    }
    cout << ans << "\n";


}

int main() {
    int test;
    cin >> test;
    while(test--){ 
        solve();
    }
    return 0;
}