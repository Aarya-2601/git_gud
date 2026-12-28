#include <iostream>
using namespace std;
int main(){
    int n, a, b, c, e = 0;
    cin >> n;
    int d[n];
    for (int i = 0; i < n; i++){
        cin >> d[i];
          if (d[a] == 1 && d[b] == 2 && d[c] == 3){
            e++;
          }
    }
    cout << e;
    for (int i = 0; i < e; i++){
        if(d[a] == 1 && d[b] == 2 && d[c] == 3){
            cout << a << b << c;
        }
    }
    return 0;
}