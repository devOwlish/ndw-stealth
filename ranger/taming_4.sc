program taming;
var

Char : Array[1..2] of string;
Zver : Array[1..4] of Cardinal;

procedure IsCurMessages;
var D : TDateTime;
begin
{5 minutes in DateTime = 5 / 1440 = 0.00347}
D := Now - (0.00697);
InJournalBetweenTimes(CharName + ': I am already performing another action.',D,Now);

{у меня глюканула строка ниже, поэтому отключил у себя}
//if LineCount > 1 then
//begin
//AddToSystemJournal('Error with target. Disconnected');
//Disconnect;
//end;
end;

procedure Hungry(NeededLevel : Integer);
var HArray : array [0..10] of String;
CurrentLevel : Integer;
HasError : Boolean;
TimeSayHungry : TDateTime;
FoodID : Cardinal;
i,c,difference : Integer;
begin
findtype($097B,0);
FoodID := FindItem;
if (NeededLevel < 0) or (NeededLevel > 10) then Exit;
HArray[0] := 'You are absolutely stuffed!';
HArray[1] := 'You are stuffed';
HArray[2] := 'hungry at all';
HArray[3] := 'You are a little hungry';
HArray[4] := 'You are somewhat hungry';
HArray[5] := 'You are REALLY hungry';
HArray[6] := 'Your stomash hurts';
HArray[7] := 'Your stomash hurts and you feel dizzy';
HArray[8] := 'You are starving';
HArray[9] := 'You are almost dying of hunger';
HArray[10] := 'You are DYING of hunger...';
HasError := true;
TimeSayHungry := Now;
UOSay('.hungry');
wait(100);
i:=0;
while i < 100 do
begin
for c := 0 to 10 do
if InJournalBetweenTimes(HArray[c],TimeSayHungry,Now) >= 0 then
begin
CurrentLevel := c;
HasError := false;
i := 100;
end;
wait(100);
i := i + 1;
end;
if HasError then
begin
AddToSystemJournal('Error with Hungry: Lag? No connect? Something else?');
Exit;
end;
difference := CurrentLevel - NeededLevel;
if difference > 0 then for i := 1 to difference do
begin
UseObject(FoodID);
wait(2000);
end;
end;

procedure First();

var
b : TDateTime;
tmp,i : integer;
lol : String;

Begin
lol:=Char[2]+': all release';

while True do
begin
IsCurMessages;
Hungry(1);

i:=0;
while i < 5 do
begin
for tmp:=1 to 4 do
begin
WaitTargetObject(zver[tmp]);
UseSkill('Animal Taming');
B:=Now+0.0001157407407;
WaitJournalLine(Now, 'You successfully tame|You failed|upset', 10000);
{WaitJournalLine(Now, lol, 10000);}
UOsay('all release');
UOsay(IntToStr(tmp));
i := i + 1;
end;
end;
End;
End;

procedure Second();
var

i,tmp : integer;
f : TDateTime;

begin
f:=Now;
while true do
begin

IsCurMessages;
Hungry(1);

i:=0;
while i < 5 do
begin
WaitJournalLine(f,Char[1]+': 1'+'|'+Char[1]+': 2'+'|'+Char[1]+': 3'+'|'+Char[1]+': 4',0);
if InJournalBetweenTimes(Char[1]+': 1',f,Now) >= 0 then tmp := 1;
if InJournalBetweenTimes(Char[1]+': 2',f,Now) >= 0 then tmp := 2;
if InJournalBetweenTimes(Char[1]+': 3',f,Now) >= 0 then tmp := 3;
if InJournalBetweenTimes(Char[1]+': 4',f,Now) >= 0 then tmp := 4;

f:=Now;
WaitTargetObject(Zver[tmp]);
UseSkill('Animal Taming');

WaitJournalLine(Now,'You successfully tame|You failed|upset', 10000);

UOsay('all release');
i := i + 1;
end;
End;
End;

begin
SetARStatus(true);
  Char[1]:='Ashe'; {Ник первого игрока }
  Char[2]:='Ecballium Elaterium'; {Ник второго игрока }
   Zver[1]:= $0081F9F6; { Animal ID }
   Zver[2]:= $00830460;
   Zver[3]:= $0083B0DF;
   Zver[4]:= $0083B1A7;


Case CharName Of
Char[1] : First();
Char[2] : Second();
else AddToSystemJournal('Error');
End;
End.