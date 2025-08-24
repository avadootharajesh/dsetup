#include<bits/stdc++.h>
using namespace std;
// lfu implementation

class LFUCache {
public:
    LFUCache(int capacity) : capacity(capacity), minfreq(1) {}
    
    int get(int key) {
        if(cache.find(key) == cache.end()) return -1;
        int value = cache[key].first;
        int freq = cache[key].second;
        freqKeys[freq].remove(key);
        if(freqKeys[freq].size() == 0) {
            freqKeys.erase(freq);
            if(freq == minfreq) minfreq++;
        }
        freqKeys[freq + 1].push_back(key);
        cache[key].second = freq + 1;
        return value;
        
    }
    
    void put(int key, int value) {
        if(capacity == 0) return;
        if(cache.find(key) != cache.end()) {
            cache[key].first = value;
            cache[key].second = 1;
            get(key);
            return;
        }
        if(cache.size() == capacity) {
            int lfukey = freqKeys[minfreq].front();
            freqKeys[minfreq].pop_front();
            if(freqKeys[minfreq].size() == 0) {
                freqKeys.erase(minfreq);
                minfreq++;
            }
            cache.erase(lfukey);
        }
        cache[key] = {value, 1};
        freqKeys[1].push_back(key);
        minfreq = 1;
    }
private:
    int capacity;
    int minfreq;
    unordered_map<int, pair<int, int>> cache; // {key, {value, freq}}
    unordered_map<int, list<int>> freqKeys; // {freq, keys}
};


int main(){
    LFUCache lfu(2);
    // operations + if get => print
    lfu.put(1, 1);
    lfu.put(2, 2);
    cout << lfu.get(1) << endl;
    lfu.put(3, 3);
    cout << lfu.get(2) << endl;
    lfu.put(4, 4);
    cout << lfu.get(1) << endl;
    cout << lfu.get(3) << endl;
    cout << lfu.get(4) << endl;
    return 0;
}