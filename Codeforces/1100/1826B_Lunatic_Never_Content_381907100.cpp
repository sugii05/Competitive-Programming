#include <iostream>
#include <vector>
#include <cmath> 

using namespace std;

int calc(int a, int b) {
    if (b == 0) return a;
    return calc(b, a%b);
}

void solve(){
    int n;
    cin >> n;
    vector<int> a(n);

    for (int i = 0; i < n; i++) {
        cin >> a[i];
        
    }

    int gcd = 0;

    if (n == 1) {
        cout << 0 << "\n";
    } else { 
        for (int g = 0; g < n/2; g++){
            gcd = calc(abs(a[g]-a[n-g-1]), gcd);
        }
        cout << gcd << "\n";



         

    }


   
    
}

int main () {
    int test;
    cin >> test;
    while(test--){
        solve();
    }
    

}