// DD1 supervised bench test. ESP32-DevKitC V4, 2 x TMC2209 in standalone 1/16.
// Read README.md before use. No homing. Set the right-angle starting pose by hand.
// Neither USB nor a serial command alone should energize the motors.
#ifdef ARDUINO
#include <Arduino.h>
#endif
#include <math.h>
constexpr int STEP_A=25, DIR_A=26, STEP_B=32, DIR_B=33;
constexpr int GATE=27, SENSE=14;  // N.O. momentary between GATE and common EN. Sense EN.
constexpr bool FLIP_A=false, FLIP_B=false; // positive must turn CCW viewed from above
constexpr double RAD_TO_PULSE=3200.0/(2.0*3.141592653589793);
constexpr int SEGMENTS=160;
int posA=0,posB=0;

bool live() {
  if (digitalRead(SENSE)!=LOW) return false;
  while (Serial.available()) {
    int c=Serial.read();
    if(c!='\r' && c!='\n') return false;  // any extra character aborts
  }
  return true;
}
bool dwellChecked(int ms) {
  for(int i=0;i<ms;i++) {
    if(!live()) return false;
    delay(1);
  }
  return live();
}
bool goToPulse(int a,int b,int millisTotal) {
  // Software bounds are relative to a manually verified origin.
  if(abs(a)>80 || abs(b)>144 || !live()) return false;
  int da=abs(a-posA),db=abs(b-posB);
  int n=da>db?da:db;
  if(n==0) return dwellChecked(millisTotal);
  int sa=(a>posA?1:-1),sb=(b>posB?1:-1);
  digitalWrite(DIR_A,(sa>0)^FLIP_A);
  digitalWrite(DIR_B,(sb>0)^FLIP_B);
  delayMicroseconds(10);
  int ea=n/2,eb=n/2;
  for(int i=0;i<n;i++){
    if(!live()) return false;
    ea+=da; eb+=db;
    if(ea>=n){digitalWrite(STEP_A,HIGH); ea-=n; posA+=sa;}
    if(eb>=n){digitalWrite(STEP_B,HIGH); eb-=n; posB+=sb;}
    delayMicroseconds(8);
    digitalWrite(STEP_A,LOW); digitalWrite(STEP_B,LOW);
    if(!dwellChecked((i+1)*millisTotal/n-i*millisTotal/n))return false;
  }
  return true;
}
bool circleOnce() {
  // Start (220,-220), center (194,-220), radius 26 mm. Negative elbow branch.
  for(int i=1;i<=SEGMENTS;i++){
    double t=2.0*3.141592653589793*i/SEGMENTS;
    double x=194.0+26.0*cos(t),y=-220.0+26.0*sin(t);
    double cb=(x*x+y*y)/(2.0*220.0*220.0)-1.0;
    if(cb<-1.0||cb>1.0)return false;
    double b=-acos(cb),a=atan2(y,x)-b/2.0;
    int ma=(int)lround(a*RAD_TO_PULSE),mb=(int)lround(b*RAD_TO_PULSE)+800;
    if(!goToPulse(ma,mb,80))return false;
  }
  return posA==0 && posB==0;
}
void setup() {
  pinMode(SENSE,INPUT_PULLUP);
  digitalWrite(GATE,HIGH); pinMode(GATE,OUTPUT); digitalWrite(GATE,HIGH);
  pinMode(STEP_A,OUTPUT); pinMode(STEP_B,OUTPUT);
  pinMode(DIR_A,OUTPUT); pinMode(DIR_B,OUTPUT);
  digitalWrite(STEP_A,LOW); digitalWrite(STEP_B,LOW);
  Serial.begin(115200);
  Serial.println("Idle. Set right angle. Hold RUN and send a, b or c. Release to stop.");
}
void loop() {
  if(!Serial.available()){delay(5);return;}
  int c=Serial.read();
  if(c!='a' && c!='b' && c!='c') return;
  if(digitalRead(SENSE)!=HIGH){Serial.println("EN fault. Disconnect and check.");return;}
  posA=0;posB=0;
  digitalWrite(GATE,LOW);
  delayMicroseconds(100);
  bool ok=dwellChecked(300);
  if(ok && c=='c')ok=circleOnce();
  else if(ok)ok=goToPulse(c=='a'?40:0,c=='b'?40:0,1200) &&
                dwellChecked(400) && goToPulse(0,0,1200);
  digitalWrite(GATE,HIGH);
  while(Serial.available())Serial.read();
  Serial.println(ok?"Complete. Release and check alignment.":"Stopped. Release and reset the pose.");
}
