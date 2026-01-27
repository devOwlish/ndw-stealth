program Carpentry;

var
stime : TDateTime;
i : integer;
ETimer : Cardinal;

const
Logs             = $1BDD;
LogsColor        = $0000;     //
IngotsColor      = $07DF;
JointingPlane    = $10E5;
TynkType         = $1EB9;
TypeItem         = $0EB4;      // lute
Trash            = $689FE28F;
WeightLimit      = 150;

{$Include 'all.inc'}

Procedure Eat;
Begin
If (GetTickCount > ETimer + (5 * 60 * 1000)) Then Begin
Hungry(1, -1);
wait(300);
ETimer := GetTickCount;
     FindTypeEx(Logs, LogsColor, ground, false);
     AddToSystemJournal(' There are ' + IntToStr(FindQuantity) + ' logs remaining');
     FindTypeEx($1BF2, IngotsColor, ground, false);
     AddToSystemJournal(' There are ' + IntToStr(FindQuantity) + ' ingots remaining');
End;
End;

procedure armslore;
begin
        if TargetPresent then CancelTarget;
        CheckTargetError(2,2);
//        CheckSave;
          {arms lore}
       WaitTargetobject(FindType($0F51, Backpack));
       UseSkill('Arms Lore');
       CheckLag (30000);
       Wait(100);
       {/ arms lore}
end;


procedure movetrash;
  begin
    Eat;
   Repeat
    FindTypeEx(TypeItem,LogsColor,backpack,false);
    if FindQuantity > 0 then
     begin
      MoveItem(finditem, 0, Trash, 0, 0, 0);
      //UOSay('sell all')
//      WaitTargetObject(finditem);
//      CheckLag (20000);
      wait(200);
     end;
   Until (Count(TypeItem) = 0);
  end;

Procedure make_item;
var
//a : Integer;
wood : Cardinal;
stime,ftime : TDateTime;
 Begin
   CancelMenu;
   CheckLag (20000);
   FindTypeEx(Logs, LogsColor, Ground, false);
   if FindQuantity > 20 then
   begin
     stime := Now;
     ftime := Now;
     wood := finditem;
     Checksave;
     WaitTargetObject(wood);
//     a := InJournalBetweenTimes('Target the ingots you wish', stime, Now);
     UseObject(FindType(JointingPlane,-1));
     WaitGump(IntToStr(TypeItem));
     CheckLag (20000);

     wait(200);
     WaitTargetObject(FindType($1BF2, Ground));


     WaitJournalLine(ftime,'You create|made|make|destroy|You lost some materials', 12000);
     CheckLag (20000);
     if TargetPresent then CancelTarget;
   end
   else
   begin
//     FindTypeEx(Logs,LogsColor,Ground,False);
//     MoveItem(finditem, 100, Backpack, 0,0,0);
//     wait(1200);
     AddToSystemJournal('I have run out of Material, oops!');
     Wait(50000);
     Eat;
   end;
 end;


procedure checkWood;
begin
FindTypeEx(Logs, LogsColor, Backpack, false);
if (FindFullQuantity < 10) then
  begin
  FindTypeEx(Logs, LogsColor, Ground, false);
  if (FindCount > 0) then
    begin
    MoveItem(finditem, 30, Backpack, 0,0,0);
    wait(500);
    end;
  end;
end;

Procedure checkTools;
  begin
if (Count(JointingPlane) < 2) then
   begin
   If TargetPresent Then CancelTarget;
   repeat
//   checkWood;
   stime := Now;
   FindTypeEx(Logs, LogsColor, Ground, false);
   WaitTargetObject(finditem);
   UseObject(FindType(TynkType,Ground));
   WaitGump(IntToStr(JointingPlane));
   WaitJournalLine(stime, 'You create|You make|made|destroy|lost|must stand', 11000);
   until (Count(JointingPlane) >= 2) or (Now > stime + (3.0/1440));
   end;
end;

procedure checkweight;
begin
  FindType(TypeItem, backpack);
  if (Findcount > 5) then
   begin
    movetrash;
   end;
end;

// =====================================================================

Begin
SetARStatus(true);
waitconnection(1000);
FindDistance := 1;
 while true do
  begin
   while not dead and connected do
    begin
     Eat;
     checkTools;
     for i:=0 to 10 do
      begin
        CheckLag (20000);
        checkWeight;
        make_item;
        Wait(100);
      end;
    end;
   while (dead) and (connected) do
    begin
     AddToSystemJournal('dead...');
     Wait(10000);
    end;
   if (not Connected) then
    begin
      repeat
      Wait(1000);
      until (Connected);
    waitconnection(3000);
    end;
  end;
end.