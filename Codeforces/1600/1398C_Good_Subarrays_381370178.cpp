#include <iostream>
#include <string>
#include <vector>
#include <map>

using namespace std;
using ll = long long;


int main (){

    int t; 
    cin >> t;

    while (t--) {
        int n; 
        cin >> n;

        string s;
        cin >> s;

        map<int, int> mappie; 
        mappie[0] = 1;

        int sum = 0;


        for(int i = 0; i < n; i++) {
            sum += (s[i]-'0');
            int diff = sum -(1 + i );
            mappie[diff]++;

        }

        ll a = 0;

        for (const auto& [key, val]: mappie) {
            a += (ll) (val)*(val-1)/2;

        } 
        cout << a << "\n";
        
    




        




        





        

       






        




       

      
    





        

        











    }
    
}