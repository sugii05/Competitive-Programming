#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

int main() {
    int t;
    cin >> t;
    while (t--) {
        int a, b, c;
        cin >> a >> b >> c;

        if (a == c || a == b || b == c) {
            cout << 0 << endl;

        }else {
            vector<int> arr = {a,b,c};
            sort(arr.begin(), arr.end());
            int d1 = arr[2]-arr[1];
            int d2 = arr[1]-arr[0];

            int ans = d1 < d2 ? d1 : d2;
            cout << ans << endl;


            
            }
    }
    

    return 0;
}