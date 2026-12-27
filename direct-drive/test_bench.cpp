// Run in this directory with g++ -std=c++17 test_bench.cpp -o /tmp/dd1 && /tmp/dd1
#include <cassert>
#include <iostream>
#include <string>
#include <algorithm>
#include <cmath>
constexpr bool LOW=0,HIGH=1;
constexpr int INPUT_PULLUP=2,OUTPUT=1;
struct Port {
  std::string input;
  void begin(int){}
  int available(){return int(input.size());}
  int read(){int c=input.front();input.erase(0,1);return c;}
  void println(const char*){}
} Serial;
bool level[40]={},hold=false;
int pulses=0,a_steps=0,b_steps=0,ms=0,release_at=-1;
int minA=0,maxA=0,minB=0,maxB=0;
double err=0;
void digitalWrite(int,int);
int digitalRead(int);
void delay(int n){ms+=n;if(release_at>=0 && ms>=release_at)hold=false;}
void delayMicroseconds(int){}
void pinMode(int,int){}
#include "bench/bench.ino"
int digitalRead(int p){assert(p==SENSE);return level[GATE]||!hold;}
void digitalWrite(int p,int v){
 if(v && (p==STEP_A||p==STEP_B)){
  assert(!level[p] && !digitalRead(SENSE));pulses++;
  if(p==STEP_A)a_steps+=level[DIR_A]?1:-1;
  else b_steps+=level[DIR_B]?1:-1;
  minA=std::min(minA,a_steps);maxA=std::max(maxA,a_steps);
  minB=std::min(minB,b_steps);maxB=std::max(maxB,b_steps);
  double a=a_steps/RAD_TO_PULSE,b=(b_steps-800)/RAD_TO_PULSE;
  err=std::max(err,std::abs(std::hypot(220*(cos(a)+cos(a+b))-194,220*(sin(a)+sin(a+b))+220)-26));
 }
 level[p]=v;
}
void run(std::string cmd){Serial.input=cmd;loop();assert(level[GATE]);}
int main(){
 setup();loop();assert(level[GATE]&&pulses==0);
 run("c");assert(pulses==0);hold=true;run("x");assert(pulses==0);
 run("a");assert(pulses==80&&a_steps==0&&b_steps==0&&maxA==40&&maxB==0);
 run("b");assert(pulses==160&&a_steps==0&&b_steps==0&&maxB==40);
 pulses=minA=maxA=minB=maxB=0;err=0;
 run("c\n");assert(a_steps==0&&b_steps==0&&pulses>400&&err<1.6);
 std::cout<<"Circle pulses "<<pulses<<" A ["<<minA<<","<<maxA<<"] B ["<<minB<<","<<maxB<<"] max radial error at simulated step edges "<<err<<" mm\n";
 assert(minA>=-80&&maxA<=80&&minB>=-144&&maxB<=144);
 pulses=0;run("cx");assert(pulses==0);
 release_at=ms+1200;run("c");assert(!hold&&pulses>0&&pulses<100);
 std::cout<<"Idle, jog return, pulse bounds, command abort and RUN release passed.\n";
}
