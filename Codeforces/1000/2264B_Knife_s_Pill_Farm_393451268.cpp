#include <bits/stdc++.h>
using namespace std;

typedef vector<int> vecint;

int main() {
    cin.tie(0);
    cout.tie(0);
    ios_base::sync_with_stdio(0);

    int tc;
    cin >> tc;
    while (tc--) {
        int n, m;
        cin >> n;
        cin >> m;

        priority_queue<int> q;

        vecint arr;
        
        for (int i = 0; i < n; i++) {
            int x; 
            cin >> x;
            arr.push_back(x);

        }
        if (m == 1) {
            cout << *max_element(arr.begin(), arr.end());
            cout << endl; 
            continue;
        }

        long long sum  = 0;
        for (int k = 0; k < m - 1; k++) {
            q.push(arr[k]);
            sum += arr[k];
            

        }
        
        long long ans = LLONG_MIN;


        for(int j = m-1; j < n; j++) {
            ans = max(ans, 1LL*m*arr[j] - sum);

            if (arr[j]< q.top()) {
                sum += (arr[j]-q.top());
                

                q.pop();
                q.push(arr[j]);
            }

            
        }


        cout << ans << "\n";


    }
}
