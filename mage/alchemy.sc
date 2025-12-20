Program Alchemy;

var
ETimer  : Cardinal;
counter : Integer;

Const
{---* Script Setup *---}

NeedName = 'a deadly poison potion'; // тут указываем шо варим
GrabCnt = 200; // кол-вл регов сколько грабать для варки
//GrabCnt2 = 450;
EmptyBottleGrCnt = 10;  // emptyBtl grab
UseKeg = false;          // false => bottles
bottleless = $0F0E;      // potion type STR{0F09}, GP{0F0A} poison  GH{0F0C}
Box = $6B29FB93;         // тут забей
Trash = $0x6783DB49;    // тут надо задать ИД - куда будет дропать готовый кег

{----* End Setup *----}
NameMenu = 'Make what?';
HstandType = $1849;
fHstandType = $0E9B;
emptykegType = $1940;
emptybottleType = $0F0E;
ExCap = $0F83;
DBlood = $0F82;
GSP = $0F09;
SScal = $0F8E;
BMoor = $0F79;
Rubiesy = $0F13;
Amethysts = $0F16;
GHP = $0F0C;
WH = $0F91;
SSapph = $0F0F;
Diamonds = $0F30;
Batwings = $0F99; {??????????}
DBones = $0F80;
GCP = $0F07;
Pumice = $0F8B;
Emerald = $0F10;

{$Include 'all.inc'}

procedure check_corpse;
var cID : cardinal;
begin
  if FindType($2006, Ground) > 0 then
  begin
    cID := finditem;
    WaitTargetObject(finditem);
    UseObject(FindType($0F51, Backpack));
    CheckLag(30000);
    Wait(500);
    addtosystemjournal('Found a corpse...');
    Ignore(cID);
  end;
end;

Procedure Eat;
Begin
If (GetTickCount > ETimer + (5 * 60 * 1000)) Then Begin
Hungry(1, -1);
wait(300);
checksave;
check_corpse;
wait(100);
ETimer := GetTickCount;
End;
End;

procedure FullDrop;
var Cnt,d : Integer;
Begin
wait(1000);
WaitConnection(3000);
CheckSave;
uosay('Skidivau Kegi');
Cnt := Count(emptykegType);
if Cnt > 0 then
begin
for d := 1 to Cnt do
begin
FindType(emptykegType,backpack);
if FindCount > 0 then
  begin
   MoveItem(finditem,0,Trash,0,0,0);
   wait(1000);
  end;
end;
end
End;


procedure ConfigNeedReagent(list:Integer; UseKeg:Boolean);
var menu : Boolean;
needregCnt,r,bpCnt,ngCnt,a,b,c : Integer;
needreg : array [1..150] of Word;
HeatStand, flacon, material : Cardinal;
flaconType : Word;
flaconCnt : Byte;
stime,ftime : TDateTime;
Begin
if (list = 1) or (list = 10) or (list = 16) then begin
if list > 1 then begin
menu := true;
end;
needregCnt := 1;
needreg[1] := MR;
end else begin
if (list = 2) or (list = 9) or (list = 15) then begin
if list > 2 then begin
menu := true;
end;
needregCnt := 1;
needreg[1] := BM;
end else begin
if (list = 3) or (list = 13) then begin
if list > 3 then begin
menu := true;
end;
needregCnt := 1;
needreg[1] := BP;
end else begin
if list = 4 then begin
needregCnt := 1;
needreg[1] := SS;
end else begin
if (list = 5) or (list = 12) or (list = 18) then begin
if list > 5 then begin
menu := true;
end;
needregCnt := 1;
needreg[1] := GA;
end else begin
if (list = 6) or (list = 14) or (list = 19) then begin
if list > 6 then begin
menu := true;
end;
needregCnt := 1;
needreg[1] := GS;
end else begin
if (list = 7) or (list = 11) or (list = 20) or (list = 24) then begin
if list > 7 then begin
menu := true;
end;
needregCnt := 1;
needreg[1] := NS;
end else begin
if (list = 8) or (list = 17) or (list = 22) then begin
if list > 8 then begin
menu := true;
end;
needregCnt := 1;
needreg[1] := SA;
end else begin
if list = 21 then begin
needregCnt := 2;
needreg[1] := ExCap;
needreg[2] := NS;
end else begin
if (list = 23) or (list = 27) then begin
if list > 23 then begin
menu := true;
end;
needregCnt := 2;
needreg[1] := DBlood;
needreg[2]:= GSP;
end else begin
if (list = 25) or (list = 28) or (list = 30) then begin
if list > 25 then begin
menu := true;
end;
needregCnt := 2;
needreg[1] := SScal;
needreg[2] := GS;
end else begin
if list = 26 then begin
needregCnt := 3;
needreg[1] := BMoor;
needreg[2] := Rubiesy;
needreg[3] := Amethysts;
end else begin
if list = 29 then begin
needregCnt := 3;
needreg[1] := WH;
needreg[2] := GHP;
needreg[3] := SSapph;
end else begin
if list = 31 then begin
needregCnt := 2;
needreg[1] := WH;
needreg[2] := Diamonds;
end else begin
if list = 32 then begin
needregCnt := 4;
needreg[1] := Batwings;
needreg[2] := Diamonds;
needreg[3] := WH;
needreg[4] := DBones;
end else begin
if list = 33 then begin
needregCnt := 4;
needreg[1] := GCP;
needreg[2] := Emerald;
needreg[3] := Pumice;
needreg[4] := DBones;
end else begin
AddToSystemJournal('Check configurations');
wait(1000);
FullDisconnect;
end;
end;
end;
end;
end;
end;
end;
end;
end;
end;
end;
end;
end;
end;
end;
end;
if UseKeg then
  begin
  flaconType := emptykegType;
  wait(500);
  AddToSystemJournal('Will be using kegs!');
  end else begin
    flaconType := emptybottleType;
    wait(500);
    AddToSystemJournal('Will be using condoms (joking..  EBottles)!');
    end;
  flaconCnt := CountGround(flaconType);
if flaconCnt > 0 then begin
AddToSystemJournal('Found flacons: '+IntToStr(flaconCnt));
end else begin
AddToSystemJournal('Cant find clacons!');
FullDisconnect;
end;

While (not Dead) do begin
{???????? ?? ????????.}
for r := 1 to needregCnt do begin
wait(1000);
WaitConnection(3000);
CheckSave;
bpCnt := Count(needreg[r]);
if bpCnt < GrabCnt then begin
ngCnt := (GrabCnt - bpCnt);
FindType(needreg[r], ground);
if FindCount > 0 then begin
AddToSystemJournal('Found Regs: '+IntToStr(findfullquantity));
Grab(finditem, ngCnt);
wait(1000);
end;
end;
end;
{--------------------------}
wait(1000);
WaitConnection(3000);
CheckSave;
FindType(HstandType, backpack);
if FindCount > 0 then begin
HeatStand := finditem;
end else begin
wait(500);
FindType(fHstandType, backpack);
if FindCount > 0 then begin
HeatStand := finditem;
end else begin
AddToSystemJournal('Need more kepocinok');
FullDisconnect;
end;
end;
wait(500);
WaitConnection(3000);
CheckSave;

FindType(flaconType, backpack);
  if FindCount >= 1 then begin
     flacon := finditem;
     if flaconType = emptykegType then begin
        Grab(flacon, GetQuantity(flacon));
        wait(1000);
        end;
  end;
  if FindCount < 1 then begin
     FindType(flaconType,ground);
     if FindCount > 0 then
        begin
         MoveItem(finditem,EmptyBottleGrCnt,backpack,0,0,0);
         wait(400);
        end;
     flacon := finditem;
     AddToSystemJournal('Flacons left: '+IntToStr(CountGround(flaconType)));
  end;
wait(500);
WaitConnection(3000);
CheckSave;
FindType(needreg[1],backpack);
if FindCount > 0 then begin
material := finditem;
AddToSystemJournal('Starting...........');
if TargetPresent then begin
CancelTarget;
wait(500);
end;
Wait(1000);
WaitConnection(5000);
CheckSave;
CancelMenu;
stime := now;
Eat;
Wait(1000);
WaitTargetObject(material);
UseObject(HeatStand);
if menu then begin
AddToSystemJournal('Menu select');
WaitMenu(NameMenu,NeedName);
end;
repeat
  a := InJournalBetweenTimes('What would you like to use bottle or keg?|Select', stime, Now);
  wait(500);
until (a >= 0) or (Now > stime + (1.0/1440));

if a >=0 then begin
  WaitTargetObject(flacon);
  WaitGump('1');
  AddToSystemJournal('Cooking!');
  ftime   := now;
  counter := 0;
  WaitConnection(3000);
  repeat
    Wait(100);
    CheckSave;
    b := InJournalBetweenTimes('You create|make anything|You stop|The keg is full|full', ftime, Now);
    c := InJournalBetweenTimes('already has another|You stop|ran out', ftime, Now);
    if (now > ftime + (3.0/1440)) then begin
    UoSay('Waiting...');
    wait(100);
    ftime := now;
    end;
    wait(900);
    counter := counter + 1;
  //until (b >= 0) or (c >= 0) or (now > stime + 500) or (not Connected);
  until (b <> -1) or (c <> -1) or (counter > 840) or (not Connected);
  WaitConnection(3000);
  //if (c >= 0) then begin
  //Ignore(flacon);
  //end;
  if TargetPresent then begin
  CancelTarget;
  wait(500);
  end;
  FullDrop;
end;
end;
end;
End;

procedure AutoSetup;
var name : array [1..33] of String;
i : Integer;
Begin
name[1] := 'lesser strength potion';
name[2] := 'lesser agility potion';
name[3] := 'refresh potion';
name[4] := 'nightsight potion';
name[5] := 'lesser cure potion';
name[6] := 'light heal potion';
name[7] := 'lesser poison potion';
name[8] := 'lesser explosion potion';
name[9] := 'agility potion';
name[10] := 'strength potion';
name[11] := 'poison potion';
name[12] := 'a cure potion';
name[13] := 'a full refresh potion';
name[14] := 'a heal potion';
name[15] := 'a greater agility potion';
name[16] := 'a greater strength potion';
name[17] := 'an explosion potion';
name[18] := 'a greater cure potion';
name[19] := 'a greater heal potion';
name[20] := 'a greater poison potion';
name[21] := 'an invisibility potion';
name[22] := 'a greater explosion potion';
name[23] := 'a homeric might potion';
name[24] := 'a deadly poison potion';
name[25] := 'a lesser mego invulnerability potion';
name[26] := 'a grand mage refresh elixir potion';
name[27] := 'a greater homeric might potion';
name[28] := 'a mego invulnerability potion';
name[29] := 'a tamla heal potion';
name[30] := 'a greater mego invulnerability potion';
name[31] := 'elixer';
name[32] := 'totem';
name[33] := 'a tamla cure potion potion';
wait(3000);
for i := 1 to 33 do begin
if name[i] = NeedName then begin
AddToSystemJournal('Selected: '+name[i]);
ConfigNeedReagent(i,UseKeg);
end;
end;
End;

BEGIN
wait(1000);
//FullDrop;
wait(200);
WaitConnection(3000);
CheckSave;
WaitConnection(3000);
FindDistance := 2;
SetArStatus(true);
AddToSystemJournal('====== * Alchemy script [by Ragnes] * ======');
AutoSetup;
END.