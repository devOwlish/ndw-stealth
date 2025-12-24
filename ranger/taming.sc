program taming;
var
Char : Array[1..2] of string;
Zver : Array[1..2] of Cardinal;

Const
KindType = $0DE1;

{$Include 'all.inc'}

procedure CheckKinds;
begin
FindType(KindType,Ground);
if (Findcount > 0) then
begin
UseObject(Finditem);
wait(500);
Ignore(Finditem);
//wait(500);
end;
if (Findcount = 0) then IgnoreReset;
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
//CheckTargetError(2,2);
Hungry(1,ground);
i:=0;
while i < 5 do
begin
for tmp:=1 to 2 do
begin
WaitTargetObject(zver[tmp]);
UseSkill('Animal Taming');
B:=Now+0.0001157407407;
WaitJournalLine(B, 'You successfully tame|You failed', 30000);
WaitJournalLine(B, lol, 15000);
CheckKinds;
UOsay('all release');
wait(200);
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
//CheckTargetError(2,2);
Hungry(1,ground);
i:=0;
while i < 10 do
begin
WaitJournalLine(f,Char[1]+': 1'+'|'+Char[1]+': 2',0);
if InJournalBetweenTimes(Char[1]+': 1',f,Now) >= 0 then tmp := 1;
if InJournalBetweenTimes(Char[1]+': 2',f,Now) >= 0 then tmp := 2;
f:=Now;
WaitTargetObject(Zver[tmp]);
UseSkill('Animal Taming');
WaitJournalLine(Now,'You successfully tame|You fail', 45000);
UOsay('all release');
i := i + 1;
end;
End;
End;

begin
SetARStatus(true);
FindVertical:=40;
Char[1]:='Ashe'; {Ник первого игрока }
Char[2]:='Ecballium Elaterium'; {Ник второго игрока }
Zver[1]:=$00836D02; {Айди животных }
Zver[2]:=$00836D03; {Айди животных }
Case CharName Of
Char[1] : First();
Char[2] : Second();
else AddToSystemJournal('Error');
End;
End.