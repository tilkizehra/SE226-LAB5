#include <iostream>
using namespace std;
double series(int n) {
    if (n==1)
        return 1;
    if (n%2==0)
        return series(n-1)-1.0 /n;
    else
        return series(n-1)+1.0 /n;
}
int main() {
    int n;
    cout<<"enter a n: ";
    cin>>n;
    cout<< "result: "<<series(n)<<endl;
    return 0;

}